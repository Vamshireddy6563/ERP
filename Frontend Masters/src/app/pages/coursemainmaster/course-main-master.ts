import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, NgForm } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { CourseMainService } from '../../services/course-main.service';

interface Institute {
  id: number;
  institute_name: string;
}

@Component({
  selector: 'app-course-main',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './course-main-master.html',
  styleUrls: ['./course-main-master.css']
})
export class CourseMainMaster implements OnInit {
  course: any = this.emptyCourse();

  editCourse: any = null;
  selectedCourse: any = null;

  courses: any[] = [];
  filteredCourses: any[] = [];
  institutes: Institute[] = [];

  durationTypes = ['Months', 'Years', 'Weeks'];
  courseModes = ['Offline', 'Online', 'Hybrid'];

  constructor(private courseService: CourseMainService, private http: HttpClient) {}

  ngOnInit(): void {
    this.loadCourses();
    this.loadInstitutes();
  }

  private emptyCourse() {
    return {
      course_main_name: '',
      course_main_code: '',
      full_course_name: '',
      course_duration: 0,
      duration_type: 'Months',
      course_mode: 'Offline',
      course_type: 0,
      fee_applied: 0,
      inst_id: 0,
      course_code: ''
    };
  }


  loadCourses(): void {
    this.courseService.getCourses().subscribe({
      next: (res) => {
        this.courses = Array.isArray(res) ? res : [];
        this.filteredCourses = [...this.courses];
      },
      error: (err) => console.error('Error fetching courses:', err)
    });
  }


  loadInstitutes(): void {
    this.http.get<Institute[]>('http://127.0.0.1:8000/institutes/').subscribe({
      next: (res) => (this.institutes = res || []),
      error: (err) => console.error('Error fetching institutes:', err)
    });
  }


  getInstituteName(id: number): string {
    const inst = this.institutes.find(i => i.id === id);
    return inst ? `${inst.institute_name} (ID: ${inst.id})` : `ID: ${id}`;
  }


  onSubmit(form: NgForm): void {
    if (form.invalid) return;

    if (this.editCourse) {
      this.updateCourse(form);
    } else {
      this.addCourse(form);
    }
  }


  private addCourse(form: NgForm): void {
    this.courseService.addCourse(this.course).subscribe({
      next: () => {
        alert('Course added successfully!');
        this.loadCourses();
        this.resetForm(form);
      },
      error: (err) => console.error('Error adding course:', err)
    });
  }


  private updateCourse(form: NgForm): void {
    if (!this.editCourse?.id) return;
    if (!confirm('Are you sure you want to update this course?')) return;

    this.courseService.updateCourse(this.editCourse.id, this.course).subscribe({
      next: () => {
        alert('Course updated successfully!');
        this.loadCourses();
        this.cancelEdit();
        this.resetForm(form);
      },
      error: (err) => console.error('Error updating course:', err)
    });
  }


  resetForm(form?: NgForm): void {
    if (form) form.resetForm();
    this.course = this.emptyCourse();
    this.editCourse = null;
  }


  editCourseRecord(c: any): void {
    this.editCourse = { ...c };
    this.course = { ...c };
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }


  cancelEdit(): void {
    this.editCourse = null;
    this.course = this.emptyCourse();
  }


  deleteCourse(id: number): void {
    if (!confirm('Are you sure you want to delete this course?')) return;

    this.courseService.deleteCourse(id).subscribe({
      next: () => {
        alert('Course deleted successfully!');
        this.loadCourses();
      },
      error: (err) => console.error('Error deleting course:', err)
    });
  }


  viewCourse(c: any): void {
    this.selectedCourse = c;
  }


  getCourseTypeLabel(val: any): string {
    if (val === 0 || val === '0') return 'Academic';
    if (val === 1 || val === '1') return 'Competitive';
    return String(val);
  }
}
