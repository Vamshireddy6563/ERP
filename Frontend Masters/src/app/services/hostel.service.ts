import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Hostel } from '../model/hostel.model';

@Injectable({ providedIn: 'root' })
export class HostelService {
  private baseUrl = 'http://127.0.0.1:8000/hostel';  // API base

  constructor(private http: HttpClient) {}

  // Get all hostels
  getHostels(): Observable<Hostel[]> {
    return this.http.get<Hostel[]>(`${this.baseUrl}/`);
  }

  // Create hostel
  addHostel(payload: Hostel): Observable<Hostel> {
    return this.http.post<Hostel>(`${this.baseUrl}/`, payload);
  }

  // Get single hostel
  getHostel(id: number): Observable<Hostel> {
    return this.http.get<Hostel>(`${this.baseUrl}/${id}`);
  }

  // Update hostel
  updateHostel(id: number, payload: Partial<Hostel>): Observable<Hostel> {
    return this.http.put<Hostel>(`${this.baseUrl}/${id}`, payload);
  }

  // Delete hostel
  deleteHostel(id: number): Observable<void> {
    return this.http.delete<void>(`${this.baseUrl}/${id}`);
  }
}
