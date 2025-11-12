import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Fee } from '../model/fee.model';

@Injectable({ providedIn: 'root' })
export class FeeService {
  private baseUrl = 'http://127.0.0.1:8000/feemaster';

  constructor(private http: HttpClient) {}

  getFees(): Observable<Fee[]> {
    return this.http.get<Fee[]>(this.baseUrl);
  }

  addFee(payload: Fee): Observable<Fee> {
    return this.http.post<Fee>(this.baseUrl, payload);
  }

  updateFee(id: number, payload: Partial<Fee>): Observable<Fee> {
    return this.http.put<Fee>(`${this.baseUrl}/${id}`, payload);
  }

  deleteFee(id: number): Observable<void> {
    return this.http.delete<void>(`${this.baseUrl}/${id}`);
  }

  getFeeMainMaster(): Observable<any[]> {
    return this.http.get<any[]>('http://127.0.0.1:8000/feemainmaster');
  }

  getSocieties(): Observable<any[]> {
    return this.http.get<any[]>('http://127.0.0.1:8000/society');
  }
}
