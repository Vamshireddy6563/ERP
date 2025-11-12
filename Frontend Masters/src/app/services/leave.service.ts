import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class LeaveService {
  private http = inject(HttpClient);
  private apiUrl = 'https://freeapi.miniprojectideas.com/api/EmployeeLeave';

  getAllLeaves(): Observable<any> {
    return this.http.get<any>(`${this.apiUrl}/GetAllLeaves`);
  }

  onAddLeave(obj: any): Observable<any> {
    return this.http.post(`${this.apiUrl}/AddLeave`, obj);
  }


  approveLeave(leaveId: number): Observable<any> {
    return this.http.get(`${this.apiUrl}/ApproveLeave?leaveId=${leaveId}`);
  }


  rejectLeave(leaveId: number): Observable<any> {
    return this.http.get(`${this.apiUrl}/RejectLeave?leaveId=${leaveId}`);
  }


  deleteLeave(leaveId: number): Observable<any> {
    return this.http.delete(`${this.apiUrl}/DeleteLeave?leaveId=${leaveId}`);
  }
}
