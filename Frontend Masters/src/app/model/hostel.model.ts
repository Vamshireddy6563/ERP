export interface Hostel {
  id?: number;                     // PK from backend
  hostel_name: string;              // Full name
  hostel_shortcode: string;         // Short code
  hostel_city: string;              // City name
  hostel_address: string;           // Full address
  society_id: number;               // FK to society
}
