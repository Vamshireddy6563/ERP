
import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Fee } from '../model/fee.model'; 

@Injectable({
  providedIn: 'root'
})
export class FeeService {
  private baseUrl = 'http://127.0.0.1:8000/feemaster';
  private mainMasterUrl = 'http://127.0.0.1:8000/feemainmaster';
  private societyUrl = 'http://127.0.0.1:8000/societies';

  constructor(private http: HttpClient) {}

  /** CRUD APIs */
  getFees(): Observable<Fee[]> {
    return this.http.get<Fee[]>(`${this.baseUrl}`);
  }

  addFee(payload: Fee): Observable<Fee> {
    return this.http.post<Fee>(`${this.baseUrl}/`, payload);
  }

  // updateFee(id: number, payload: Partial<Fee>): Observable<Fee> {
  //   return this.http.put<Fee>(`${this.baseUrl}/${id}/`, payload);
  // }

  updateFee(id: number, payload: any): Observable<any> {
  // Add trailing slash
  console.log('PUT URL:', `${this.baseUrl}/${id}`, 'Payload:', payload);
  return this.http.put(`${this.baseUrl}/${id}/`, payload);
}


deleteFee(id: number): Observable<void> {
  return this.http.delete<void>(`${this.baseUrl}/${id}/`);
}

//   deleteFee(id: number): Observable<void> {
//   // ✅ Fixed URL (removed trailing slash)
//   return this.http.delete<void>(`${this.baseUrl}/${id}`);
// }


  getFeeMainMasters(): Observable<any[]> {
    return this.http.get<any[]>(`${this.mainMasterUrl}/`);
  }

  getSocieties(): Observable<any[]> {
    return this.http.get<any[]>(`${this.societyUrl}/`);
  }
}