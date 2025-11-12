import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Vehicle } from '../model/vehicle.model';

@Injectable({
  providedIn: 'root'
})
export class VehicleService {
  private API_URL = 'http://127.0.0.1:8000';
  private baseurl = 'http://127.0.0.1:8000/vehicles';
 

  constructor(private http: HttpClient) {}

  getInstitutes() {
    return this.http.get<any[]>(`${this.API_URL}/institutes/`);
  }

  getAll(){
     return this.http.get<any[]>(`${this.API_URL}/vehicles/`);
  }

  getById(id: number){
    return this.http.get<Vehicle>(`${this.API_URL}/vehicles/${id}`);
  }

  create(vehicle: Vehicle) {
     //return this.http.post<Vehicle>(`${this.API_URL}/vehicles/`, vehicle);
    return this.http.post<Vehicle>(this.baseurl, vehicle);
  }

  update(id: number, vehicle: any) {
    return this.http.put(`${this.API_URL}/vehicles/${id}`, vehicle);
    //return this.http.put<Vehicle>(`${this.API_URL}/${id}`, vehicle);
  }

  delete(id: number) {
    return this.http.delete(`${this.API_URL}/vehicles/${id}`);
    //return this.http.delete<void>(`${this.API_URL}/${id}`);
  }
}
