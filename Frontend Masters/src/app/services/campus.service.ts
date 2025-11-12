import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Campus } from '../pages/campus/campus.component';

@Injectable({ providedIn: 'root' })
export class CampusService {
  private baseUrl = 'http://127.0.0.1:8000/campus';

  constructor(private http: HttpClient) {}

  getCampuses(): Observable<Campus[]> {
    return this.http.get<Campus[]>(this.baseUrl);
  }

  addCampus(payload: Campus): Observable<Campus> {
    return this.http.post<Campus>(this.baseUrl, payload);
  }

  updateCampus(id: number, payload: Partial<Campus>): Observable<Campus> {
    return this.http.put<Campus>(`${this.baseUrl}/${id}`, payload);
  }

  deleteCampus(id: number): Observable<void> {
    return this.http.delete<void>(`${this.baseUrl}/${id}`);
  }
}
