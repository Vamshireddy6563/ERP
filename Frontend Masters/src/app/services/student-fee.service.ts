import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class StudentFeeService {
  private baseUrl = 'http://127.0.0.1:8000/student-fee'; // matches your Swagger group

  constructor(private http: HttpClient) {}

  /** Get all */
  getAll(): Observable<any[]> {
    return this.http.get<any[]>(`${this.baseUrl}/`);
  }

  /** Get by id */
  getById(id: number): Observable<any> {
    return this.http.get<any>(`${this.baseUrl}/${id}`);
  }

  /** Create */
  create(payload: any): Observable<any> {
    return this.http.post<any>(`${this.baseUrl}/`, payload);
  }

  /** Update */
  update(id: number, payload: any): Observable<any> {
    return this.http.put<any>(`${this.baseUrl}/${id}`, payload);
  }

  /** Delete */
  delete(id: number): Observable<any> {
    return this.http.delete<any>(`${this.baseUrl}/${id}`);
  }
}
