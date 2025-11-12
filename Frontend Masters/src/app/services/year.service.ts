import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Year } from '../model/year.model';

@Injectable({ providedIn: 'root' })
export class YearService {
  private baseUrl = 'http://127.0.0.1:8000/years';

  constructor(private http: HttpClient) {}

  getYears(): Observable<Year[]> {
    return this.http.get<Year[]>(this.baseUrl);
  }

  addYear(payload: Year): Observable<Year> {
    return this.http.post<Year>(this.baseUrl, payload);
  }

  updateYear(id: number, payload: Partial<Year>): Observable<Year> {
    return this.http.put<Year>(`${this.baseUrl}/${id}`, payload);
  }

  deleteYear(id: number): Observable<void> {
    return this.http.delete<void>(`${this.baseUrl}/${id}`);
  }
}
