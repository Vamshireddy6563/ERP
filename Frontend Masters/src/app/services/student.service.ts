import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Student } from '../model/student.model';


@Injectable({
  providedIn: 'root'
})
export class StudentService {
  private baseUrl = 'http://127.0.0.1:8000/students';

  constructor(private http: HttpClient) {}

  getStudents(): Observable<Student[]> {
    return this.http.get<Student[]>(this.baseUrl);
  }

  addStudent(student: Student): Observable<Student> {
    return this.http.post<Student>(this.baseUrl, student);
  }

  updateStudent(student_id: number, student: Student): Observable<Student> {
    return this.http.put<Student>(`${this.baseUrl}/${student_id}`, student);
  }

  deleteStudent(student_id: number): Observable<any> {
    return this.http.delete(`${this.baseUrl}/${student_id}`);
  }
}
