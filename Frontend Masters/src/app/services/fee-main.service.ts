import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { FeeMain } from '../model/feemain.model';

@Injectable({ providedIn: 'root' })
export class FeeMainService {
  private baseUrl = 'http://127.0.0.1:8000/feemainmaster';

  constructor(private http: HttpClient) {}

  /** Get all Fee Main records */
  getFees(): Observable<FeeMain[]> {
    return this.http.get<FeeMain[]>(`${this.baseUrl}/`);
  }

  /** Add a new Fee Main */
  addFee(payload: FeeMain): Observable<FeeMain> {
    return this.http.post<FeeMain>(`${this.baseUrl}/`, payload);
  }

  /** Update Fee Main */
  updateFee(id: number, payload: Partial<FeeMain>): Observable<FeeMain> {
    return this.http.put<FeeMain>(`${this.baseUrl}/${id}/`, payload);
  }

  /** Delete Fee Main */
  deleteFee(id: number): Observable<void> {
    return this.http.delete<void>(`${this.baseUrl}/${id}/`);
  }
}
