import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { VehicleRoute } from '../model/vehicleroutemaster.model';

@Injectable({
  providedIn: 'root'
})
export class VehicleRouteService {
  
  private baseUrl = 'http://127.0.0.1:8000';

  constructor(private http: HttpClient) {}

  getCampuses() {
    return this.http.get<any[]>(`${this.baseUrl}/campus/`);
  }


  getAll(): Observable<VehicleRoute[]> {
    
    return this.http.get<any[]>(`${this.baseUrl}/vehicle-routes/`);
    
  }

  getById(id: number): Observable<VehicleRoute> {
   return this.http.get<VehicleRoute>(`${this.baseUrl}/vehicle-routes/${id}`);
    
  }

  create(route: VehicleRoute) {
    return this.http.post(`${this.baseUrl}/vehicle-routes/`, route);
  }

  update(id: number, route: VehicleRoute): Observable<VehicleRoute> {
    return this.http.put<VehicleRoute>(`${this.baseUrl}/vehicle-routes/${id}`, route);
  }

  delete(id: number): Observable<any> {
    return this.http.delete(`${this.baseUrl}/vehicle-routes/${id}`);
  }
}
