import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { UserRole } from '../pages/userroles/userroles';

@Injectable({ providedIn: 'root' })
export class UserRoleService {
  private baseUrl = 'http://127.0.0.1:8000/user_roles';

  constructor(private http: HttpClient) {}

  getRoles(): Observable<UserRole[]> {
    return this.http.get<UserRole[]>(this.baseUrl);
  }

  addRole(payload: UserRole): Observable<UserRole> {
    return this.http.post<UserRole>(this.baseUrl, payload);
  }

  updateRole(id: number, payload: UserRole): Observable<UserRole> {
    return this.http.put<UserRole>(`${this.baseUrl}/${id}`, payload);
  }

  deleteRole(id: number): Observable<void> {
    return this.http.delete<void>(`${this.baseUrl}/${id}`);
  }
}
