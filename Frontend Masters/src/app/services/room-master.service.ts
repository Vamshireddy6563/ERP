import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Room } from '../model/room.model';

@Injectable({
  providedIn: 'root'
})
export class RoomMasterService {
  private apiUrl = 'http://127.0.0.1:8000/room_master';
  private floorUrl = 'http://127.0.0.1:8000/floormaster';
  private hostelUrl = 'http://127.0.0.1:8000/hostel';
  private campusUrl = 'http://127.0.0.1:8000/campus';

  constructor(private http: HttpClient) {}

  // Rooms
  getAll(): Observable<Room[]> {
    return this.http.get<Room[]>(this.apiUrl + '/');
  }

   getCampuses() {
      return this.http.get<any[]>(this.campusUrl);
    }

    getFloors() {
      return this.http.get<any[]>(this.floorUrl);
    }

  getHostels() {
    return this.http.get<any[]>(this.hostelUrl);
  }


  getById(id: number): Observable<Room> {
    return this.http.get<Room>(`${this.apiUrl}/${id}/`);
  }

  create(data: Room): Observable<any> {
    return this.http.post(this.apiUrl + '/', data);
  }

  update(id: number, data: Room): Observable<any> {
    return this.http.put(`${this.apiUrl}/${id}/`, data);
  }

  delete(id: number): Observable<any> {
    return this.http.delete(`${this.apiUrl}/${id}/`);
  }
  
  }