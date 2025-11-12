import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, NgForm } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { StudentAdmissionService } from '../../services/student-admission.service';

@Component({
  selector: 'app-student-admission',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './student_admission.html',
  styleUrls: ['./student_admission.css']
})
export class StudentAdmissionComponent implements OnInit {

  admissionList: any[] = [];
  admission: any = this.getEmptyAdmission();
  selectedAdmission: any = null;
  editing = false;

  // Master Data
  yearList: any[] = [];
  courseList: any[] = [];
  instituteList: any[] = [];
  campusList: any[] = [];
  filteredCampusList: any[] = [];
  sectionList: any[] = [];
  vehicleRoutes: any[] = [];
  vehicleStops: any[] = [];
  filteredVehicleStops: any[] = [];
  vehicles: any[] = [];
  floorList: any[] = [];
  roomList: any[] = [];
  studentMasterList: any[] = [];

  constructor(private http: HttpClient, private admissionService: StudentAdmissionService) {}

  ngOnInit() {
    this.loadAdmissions();
    this.loadMasters();
  }

  loadAdmissions() {
    this.admissionService.getAdmissions().subscribe({
      next: data => this.admissionList = data || [],
      error: err => console.error('Error loading admissions:', err)
    });
  }



  loadMasters() {
    this.http.get<any[]>('http://127.0.0.1:8000/years/').subscribe(d => this.yearList = d || []);
    this.http.get<any[]>('http://127.0.0.1:8000/courses/').subscribe(d => this.courseList = d || []);
    this.http.get<any[]>('http://127.0.0.1:8000/institutes/').subscribe(d => this.instituteList = d || []);
    this.http.get<any[]>('http://127.0.0.1:8000/campus/').subscribe(d => this.campusList = d || []);
    this.http.get<any[]>('http://127.0.0.1:8000/sections/').subscribe(d => this.sectionList = d || []);
    this.http.get<any[]>('http://127.0.0.1:8000/vehicle-routes/').subscribe(d => this.vehicleRoutes = d || []);
    this.http.get<any[]>('http://127.0.0.1:8000/vehicle_stops/').subscribe(d => this.vehicleStops = d || []);
    this.http.get<any[]>('http://127.0.0.1:8000/vehicles/').subscribe(d => this.vehicles = d || []);
    this.http.get<any[]>('http://127.0.0.1:8000/floormaster/').subscribe(d => this.floorList = d || []);
    this.http.get<any[]>('http://127.0.0.1:8000/room_master/').subscribe(d => this.roomList = d || []);
    this.http.get<any[]>('http://127.0.0.1:8000/students/').subscribe(d => this.studentMasterList = d || []);
  }



  onInstituteChange(event: any) {
    const id = Number(event.target.value);
    this.filteredCampusList = this.campusList.filter(c => c.inst_id === id);
    this.admission.campus_id = '';
  }

  onVehicleRouteChange(event: any) {
    const id = Number(event.target.value);
    this.filteredVehicleStops = this.vehicleStops.filter(s => s.route_id === id);
    this.admission.vehicle_stop_id = '';
  }

  saveAdmission(form: NgForm) {
    if (!form.valid) return alert('Please fill all required fields!');
    const id = this.admission?.master_id;
    const req$ = this.editing && id
      ? this.admissionService.updateAdmission(id, this.admission)
      : this.admissionService.createAdmission(this.admission);
    req$.subscribe({
      next: () => {
        alert(this.editing ? 'Updated successfully!' : 'Saved successfully!');
        this.loadAdmissions();
        this.resetForm(form);
      },
      error: err => alert('Error saving: ' + err.message)
    });
  }

  viewAdmission(adm: any) {
    this.selectedAdmission = adm;
    const modal = new (window as any).bootstrap.Modal(document.getElementById('viewModal'));
    modal.show();
  }

  editAdmission(adm: any) {
    this.admission = { ...adm };
    this.editing = true;
  }

  deleteAdmission(id: number) {
    if (!confirm('Are you sure you want to delete this record?')) return;
    this.admissionService.deleteAdmission(id).subscribe({
      next: () => {
        alert('Deleted successfully!');
        this.loadAdmissions();
      },
      error: err => alert('Error deleting: ' + err.message)
    });
  }

  resetForm(form: NgForm) {
    form.resetForm();
    this.admission = this.getEmptyAdmission();
    this.filteredCampusList = [];
    this.filteredVehicleStops = [];
    this.editing = false;
  }

  getEmptyAdmission() {
    return {
      year_id: '',
      academic_course_id: '',
      competancy_course_id: 0,
      course_type: 0,
      campus_id: '',
      inst_id: '',
      school_id: '',
      sec_id: '',
      roll_no: '',
      hostel: false,
      bus: false,
      medium: '',
      user_name: '',
      student_id: '',
      vehicle_route_id: '',
      vehicle_stop_id: '',
      vehicle_id: '',
      floor_id: '',
      room_id: '',
      student_status: 'Active',
      smc_order: 0
    };

    
  }
}
