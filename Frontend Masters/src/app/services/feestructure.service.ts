import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class FeeDetailsService {
  private baseUrl = 'http://127.0.0.1:8000';
   private feemainUrl = 'http://127.0.0.1:8000/feemainmaster';
   private feemasterUrl = 'http://127.0.0.1:8000/feemaster/';
   private courseUrl = 'http://127.0.0.1:8000/courses';
   private societyUrl = 'http://127.0.0.1:8000/societies';

  constructor(private http: HttpClient) {}

 getSocieties(): Observable<any[]> {
    return this.http.get<any[]>(this.societyUrl + '/');
  }

   getCourses(): Observable<any[]> {
    return this.http.get<any[]>(this.courseUrl + '/');
  }

   getAlll() {
      return this.http.get<any[]>(this.feemasterUrl);
    }

  getAllFees() {
    return this.http.get<any[]>(this.feemainUrl);
  }

  getInstitutes() {
    return this.http.get<any[]>(`${this.baseUrl}/institutes/`);
  }
   getCampuses() {
    return this.http.get<any[]>(`${this.baseUrl}/campus/`);
  }
  


 //feestructure
  getAll(){
    return this.http.get<any[]>(`${this.baseUrl}/fee_structure/`);
    
  }

  create(data: any) {
    return this.http.post(`${this.baseUrl}/fee_structure/`, data);
    
  }

  update(id: number, data: any) {
    return this.http.put(`${this.baseUrl}/fee_structure/${id}`, data);
    
  }

  delete(id: number) {
     return this.http.delete(`${this.baseUrl}/fee_structure/${id}`);

    
    
  }
}