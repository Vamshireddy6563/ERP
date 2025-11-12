import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { map } from 'rxjs/operators';

@Injectable({
  providedIn: 'root'
})
export class UserService {
  private API_URL = 'http://127.0.0.1:8000';

  constructor(private http: HttpClient) {}




  // onLogin(){
  //   return this.http.get("http://127.0.0.1:8000/users/email"
      
  //   );
  // }




//   onLogin(email: string) {
//   return this.http.get(`http://127.0.0.1:8000/users/email?email=${email}`);
// }


onLogin(email: string) {
  return this.http.get(`http://127.0.0.1:8000/users/email/${email}`);
}


  // ======== INSTITUTES ========
  getInstitutes() {
    return this.http.get<any[]>(`${this.API_URL}/institutes/`);
  }

  // ======== CAMPUSES ========
  getCampuses() {
    return this.http.get<any[]>(`${this.API_URL}/campus/`).pipe(
      map((campuses: any[]) =>
        campuses.map(c => ({
          id: c.id || c.campus_id, // ✅ handle both cases
          campus_name: c.campus_name || c.name || 'Unnamed Campus',
          inst_id: c.inst_id || c.institute_id || null
        }))
      )
    );
  }

  // ======== USERS ========
  getUsers() {
    return this.http.get<any[]>(`${this.API_URL}/users/`);
  }

  addUser(user: any) {
    return this.http.post(`${this.API_URL}/users/`, user);
  }

  updateUser(id: number, user: any) {
    return this.http.put(`${this.API_URL}/users/${id}/`, user);
  }

  deleteUser(id: number) {
    return this.http.delete(`${this.API_URL}/users/${id}/`);
  }

  getUserRoles() {
    return this.http.get<any[]>(`${this.API_URL}/user_roles/`);
  }
}
