import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class StudentAdmissionService {

  // ✅ Base API URL — adjust if backend URL differs
  private baseUrl = 'http://127.0.0.1:8000/student_admission';

  constructor(private http: HttpClient) {}

  /** 🔹 Get all student admission records */
  getAdmissions(): Observable<any[]> {
    return this.http.get<any[]>(`${this.baseUrl}/`);
  }

  /** 🔹 Get a single admission record by ID */
  getAdmissionById(id: number): Observable<any> {
    return this.http.get<any>(`${this.baseUrl}/${id}`);
  }

  /** 🔹 Create a new admission entry (POST) */
  createAdmission(admission: any): Observable<any> {
    return this.http.post<any>(`${this.baseUrl}/`, admission);
  }

  /** 🔹 Update existing admission (PUT) */
  updateAdmission(id: number, admission: any): Observable<any> {
    return this.http.put<any>(`${this.baseUrl}/${id}`, admission);
  }

  /** 🔹 Delete admission by ID (DELETE) */
  deleteAdmission(id: number): Observable<any> {
    return this.http.delete<any>(`${this.baseUrl}/${id}`);
  }
}
