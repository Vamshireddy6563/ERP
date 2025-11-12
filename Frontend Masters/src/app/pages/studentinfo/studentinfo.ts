import { Component, OnInit } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { StudentService } from '../../services/student.service';
import { Student } from '../../model/student.model';
@Component({
  selector: 'app-studentinfo',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './studentinfo.html',
})
export class Studentinfo implements OnInit {
  students: Student[] = [];
  student: Student = this.initializeStudent();
  viewData: Student | null = null;
  isEditing = false;
  isViewing = false;

  constructor(private studentService: StudentService) {}

  ngOnInit(): void {
    this.getStudents();
  }

  getStudents() {
    this.studentService.getStudents().subscribe({
      next: (data) => (this.students = data),
      error: (err) => console.error('Error fetching students', err),
    });
  }

  onSubmit() {
    const payload: Student = {
      ...this.student,
      father_annual_income: Number(this.student.father_annual_income),
      previous_marks: Number(this.student.previous_marks),
      student_no: Number(this.student.student_no),
      dob: this.student.dob || new Date().toISOString().slice(0, 10),
    };

    if (this.isEditing && this.student.student_id) {
      this.studentService.updateStudent(this.student.student_id, payload).subscribe({
        next: () => {
          alert('Student updated successfully!');
          this.getStudents();
          this.resetForm();
        },
        error: (err) => console.error('Error updating student', err),
      });
    } else {
      this.studentService.addStudent(payload).subscribe({
        next: () => {
          alert('Student added successfully!');
          this.getStudents();
          this.resetForm();
        },
        error: (err) => console.error('Error adding student', err),
      });
    }
  }

  onEdit(st: Student) {
    this.student = { ...st };
    this.isEditing = true;
    this.viewData = null;  
    // this.isViewing = false;
  }

  // onView(st: Student) {
  //   this.student = { ...st };
  //   this.isViewing = true;
  //   this.isEditing = false;
  // }

onView(s: Student): void {
  this.viewData = s;
}

closeView(): void {
  this.viewData = null;
}

  onDelete(student_id: number) {
    if (confirm('Are you sure you want to delete this student?')) {
      this.studentService.deleteStudent(student_id).subscribe({
        next: () => this.getStudents(),
        error: (err) => console.error('Error deleting student', err),
      });
    }
  }

  resetForm() {
    this.student = this.initializeStudent();
    this.isEditing = false;
    this.viewData = null;
    // this.isViewing = false;
  }

  initializeStudent(): Student {
    return {
      first_name: '',
      surname: '',
      father_name: '',
      mother_name: '',
      gender: '',
      mobile_no: '',
      street: '',
      city: '',
      district: '',
      state: '',
      zip: '',
      father_occupation: '',
      father_annual_income: 0,
      nationality: 'india',
      religion: '',
      email: '',
      mole1: '',
      mole2: '',
      caste: '',
      sub_caste: '',
      student_no: 0,
      admission_no: '',
      student_status: '',
      dob: new Date().toISOString().slice(0, 10),
      previous_course: '',
      previous_school: '',
      previous_city: '',
      previous_marks: 0,
      land_number: '',
      aadhar_no: '',
    };
  }
}
