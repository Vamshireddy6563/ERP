import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { VehicleStop } from '../model/vehiclestop.model';

@Injectable({
  providedIn: 'root'
})
export class VehicleStopService {
  private baseUrl = 'http://127.0.0.1:8000/vehicle_stops/';
  private routeUrl = 'http://127.0.0.1:8000/vehicle-routes';
  private YearUrl = 'http://127.0.0.1:8000/years';

  constructor(private http: HttpClient) {}
 getyears(): Observable<any[]> {
    return this.http.get<any[]>(`${this.YearUrl}/`);
  }


   getroutes(): Observable<any[]> {
    return this.http.get<any[]>(`${this.routeUrl}/`);
  }

  getAll(): Observable<VehicleStop[]> {
    return this.http.get<VehicleStop[]>(this.baseUrl);
  }

  getById(id: number): Observable<VehicleStop> {
    return this.http.get<VehicleStop>(`${this.baseUrl}${id}/`);
  }

  create(vehicleStop: VehicleStop): Observable<VehicleStop> {
    return this.http.post<VehicleStop>(this.baseUrl, vehicleStop);
  }

  update(id: number, vehicleStop: VehicleStop): Observable<VehicleStop> {
    return this.http.put<VehicleStop>(`${this.baseUrl}${id}/`, vehicleStop);
  }

  delete(id: number): Observable<any> {
    return this.http.delete(`${this.baseUrl}${id}/`);
  }
}
