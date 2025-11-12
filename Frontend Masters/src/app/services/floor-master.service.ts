import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class FloorMasterService {
  // 🔗 Replace this with your actual Swagger API endpoint
  private apiUrl = 'http://127.0.0.1:8000/floormaster';
  private baseUrl = 'http://127.0.0.1:8000/hostel';
  private campurl = 'http://127.0.0.1:8000/campus';

  constructor(private http: HttpClient) {}
   getHostels() {
      return this.http.get<any[]>(`${this.baseUrl}/`);
  }
    getCampuses() {
      return this.http.get<any[]>(this.campurl);
    }

  getAll(): Observable<any[]> {
    return this.http.get<any[]>(this.apiUrl);
  }

  getById(id: number): Observable<any> {
    return this.http.get<any>(`${this.apiUrl}/${id}`);
  }

  create(data: any): Observable<any> {
    return this.http.post(this.apiUrl, data);
  }

  update(id: number, data: any): Observable<any> {
    return this.http.put(`${this.apiUrl}/${id}/`, data);
  }

  delete(id: number): Observable<any> {
    return this.http.delete(`${this.apiUrl}/${id}/`);
  }
}
