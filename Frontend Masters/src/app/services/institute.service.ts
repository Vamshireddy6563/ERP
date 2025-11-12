import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

interface Institute {
  id?: number;
  institute_name: string;
  short_code: string;
}

@Injectable({ providedIn: 'root' })
export class InstituteService {
  private baseUrl = 'http://127.0.0.1:8000/institutes';

  constructor(private http: HttpClient) {}

  getInstitutes(): Observable<Institute[]> {
    return this.http.get<Institute[]>(this.baseUrl);
  }

  addInstitute(payload: Institute): Observable<Institute> {
    return this.http.post<Institute>(this.baseUrl, payload);
  }

  updateInstitute(id: number, payload: Partial<Institute>): Observable<Institute> {
    return this.http.put<Institute>(`${this.baseUrl}/${id}`, payload);
  }

  deleteInstitute(id: number): Observable<void> {
    return this.http.delete<void>(`${this.baseUrl}/${id}`);
  }
}
