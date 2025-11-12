import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { CourseService } from '../../services/course.service';

@Component({
  selector: 'app-course',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './course-master.html',
  styleUrls: ['./course-master.css']
})
export class CourseMaster implements OnInit {
  course = {
    main_course_id: 0,
    course_name: '',
    course_order: 0,
    inst_id: 0,
    course_type: false,
    fee_applied: false,
    duration_type: 'Months',
    course_fullname: ''
  };

  courses: any[] = [];
  filteredCourses: any[] = [];
  selectedCourse: any = null;
  editCourse: any = null;

  // Dropdown data
  courseTypes = ['Core', 'Elective', 'UG', 'PG', 'Diploma', 'Certificate'];
  durationTypes = ['Months', 'Years', 'Weeks', 'Days'];

  // Filters
  filterType = 'All';
  filterDuration = 'All';
  searchTerm = '';

  constructor(private courseService: CourseService) {}

  ngOnInit(): void {
    this.loadCourses();
  }

  loadCourses() {
    this.courseService.getCourses().subscribe({
      next: (res) => {
        this.courses = Array.isArray(res) ? res : [];
        this.filteredCourses = [...this.courses];
      },
      error: (err) => console.error('Error loading courses:', err)
    });
  }

  onSubmit(form: any) {
    if (this.editCourse) {
      this.updateCourse();
      return;
    }

    this.courseService.addCourse(this.course).subscribe({
      next: (res) => {
        this.courses.push(res);
        this.applyFilters();
        this.resetForm();
      },
      error: (err) => console.error('Error adding course:', err)
    });
  }

  viewCourse(c: any) {
    this.selectedCourse = c;
  }

  editCourseRecord(c: any) {
    this.editCourse = { ...c };
    this.course = { ...c };
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  updateCourse() {
    if (!confirm('Are you sure you want to update this course?')) return;

    this.courseService.updateCourse(this.editCourse.id, this.course).subscribe({
      next: () => {
        this.loadCourses();
        this.cancelEdit();
      },
      error: (err) => console.error('Error updating course:', err)
    });
  }

  deleteCourse(id: number) {
    console.log('Deleting course with id:', id);
    if (!confirm('Are you sure you want to delete this course?')) return;

    this.courseService.deleteCourse(id).subscribe({
      next: () => {
        this.courses = this.courses.filter(c => c.course_id !== id);
        this.applyFilters();
        alert('Course deleted successfully');
      },
      error: (err) => console.error('Error deleting course:', err)
    });
  }

  cancelEdit() {
    this.editCourse = null;
    this.resetForm();
  }

  resetForm() {
    this.course = {
      main_course_id: 0,
      course_name: '',
      course_order: 0,
      inst_id: 0,
      course_type: false,
      fee_applied: false,
      duration_type: 'Months',
      course_fullname: ''
    };
  }

  applyFilters() {
    const term = this.searchTerm.trim().toLowerCase();
    this.filteredCourses = this.courses.filter(c => {
      const typeMatch = this.filterType === 'All' || c.course_type === this.filterType;
      const durationMatch = this.filterDuration === 'All' || c.duration_type === this.filterDuration;
      const searchMatch = !term || (c.course_name && c.course_name.toLowerCase().includes(term));
      return typeMatch && durationMatch && searchMatch;
    });
  }

  resetFilters() {
    this.filterType = 'All';
    this.filterDuration = 'All';
    this.searchTerm = '';
    this.applyFilters();
  }
}
