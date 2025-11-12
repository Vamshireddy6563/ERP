import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class SocietyService {
  private apiUrl = 'http://127.0.0.1:8000/societies';

  constructor(private http: HttpClient) {}

  getSocieties(): Observable<any[]> {
    return this.http.get<any[]>(this.apiUrl + '/');
  }

  addSociety(data: any): Observable<any> {
    return this.http.post<any>(this.apiUrl + '/', data);
  }

  updateSociety(id: number, data: any): Observable<any> {
    return this.http.put<any>(`${this.apiUrl}/${id}`, data);
  }

  deleteSociety(id: number): Observable<any> {
    return this.http.delete<any>(`${this.apiUrl}/${id}`);
  }
}
