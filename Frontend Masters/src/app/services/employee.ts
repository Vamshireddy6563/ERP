import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { APIReponseModel } from '../model/Employee.model';
import { map } from 'rxjs/operators';

@Injectable({
  providedIn: 'root'
})
export class EmployeeService {
   private apiUrl = 'https://freeapi.miniprojectideas.com/api/EmployeeLeave';

  constructor(private http: HttpClient) { }

  // onLogin(obj:any){
  //   return this.http.post("https://freeapi.miniprojectideas.com/api/EmployeeLeave/Login",
  //     obj
  //   );
  // }

onLogin(obj:any){
    return this.http.post("http://127.0.0.1:8000/users/email",
      obj
    );
  }




   addEmployee(employeeObj: any): Observable<any> {
    return this.http.post(`${this.apiUrl}/AddEmployee`, employeeObj);
  }
  getAllEmployee(): Observable<APIReponseModel>{
    return this.http.get<APIReponseModel>("https://freeapi.miniprojectideas.com/api/EmployeeLeave/GetEmployees")
  }

  getDept() {
    return this.http.get("https://freeapi.miniprojectideas.com/api/EmployeeLeave/GetDepartments").pipe(
      map((res: any)=> res.data)
    );
  }

    getRoles() {
    return this.http.get("https://freeapi.miniprojectideas.com/api/EmployeeLeave/GetAllRoles").pipe(
      map((res: any)=> res.data)
    );
  }
   onsaveNewEmployee(obj:any){
    return this.http.post("https://freeapi.miniprojectideas.com/api/EmployeeLeave/CreateEmployee",
      obj
    );
  }

  
}
