from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel
from fastapi.responses import JSONResponse
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from databases import Database
from contextlib import asynccontextmanager
import logging

logging.basicConfig(
    filename="webhook.log",          
    level=logging.INFO,            
    format="%(asctime)s - %(levelname)s - %(message)s",
)

DATABASE_URL = "mysql+pymysql://root@localhost:3306/webhook_db"
database = Database(DATABASE_URL)

email_config = ConnectionConfig(
    MAIL_USERNAME="jagadeesh.thaniparthi@gmail.com",
    MAIL_PASSWORD="ziws rcbk lpdz hwkd",  
    MAIL_FROM="jagadeesh.thaniparthi@gmail.com",
    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
)

WEBHOOK_TOKEN = "b701da0dea5cc64c01037767f12187f9"

class WebhookPayload(BaseModel):
    payment_id: str
    event_type: str
    amount: float
    user_id: str
    user_email: str

@asynccontextmanager
async def lifespan(app: FastAPI):
    await database.connect()
    yield
    await database.disconnect()

app = FastAPI(lifespan=lifespan)

@app.post("/webhook/test")
async def webhook_test(payload: WebhookPayload, x_webhook_token: str = Header(None)):
    if x_webhook_token != WEBHOOK_TOKEN:
        logging.warning(f"Invalid webhook token attempt for payment_id={payload.payment_id}")
        raise HTTPException(status_code=403, detail="Invalid webhook token")

    status = "success" if "success" in payload.event_type.lower() else "failed"

    query = """
        INSERT INTO payments (payment_id, user_id, amount, status, user_email)
        VALUES (:payment_id, :user_id, :amount, :status, :user_email)
        ON DUPLICATE KEY UPDATE status=:status, amount=:amount, user_email=:user_email
    """

    params = {
        "payment_id": payload.payment_id,
        "user_id": payload.user_id,
        "amount": payload.amount,
        "status": status,
        "user_email": payload.user_email,
    }

    await database.execute(query, params)
    logging.info(f"Payment {payload.payment_id} stored successfully with status {status}")

    if payload.user_email:
        message = MessageSchema(
            subject="Payment Status",
            recipients=[payload.user_email],
            body=f"Hello,\n\nYour payment of ₹{payload.amount} (ID: {payload.payment_id}) has {status}.\n\nThank you!\n\nNSN Infotech",
            subtype="plain",
        )
        try:
            await FastMail(email_config).send_message(message)
            logging.info(f"Email sent successfully to {payload.user_email}")
        except Exception as e:
            logging.error(f"Failed to send email: {e}")

    return JSONResponse(
        status_code=200,
        content={"message": f"Webhook processed successfully", "status": status},
    )
