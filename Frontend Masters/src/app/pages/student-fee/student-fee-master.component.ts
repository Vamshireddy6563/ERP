import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, NgForm } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { StudentFeeService } from '../../services/student-fee.service';

@Component({
  selector: 'app-student-fee-master',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './student-fee-master.html',
  styleUrls: ['./student-fee-master.css']
})
export class StudentFeeMasterComponent implements OnInit {

  feeList: any[] = [];
  fee: any = this.emptyFee();
  selectedFee: any = null;
  editing = false;

  // masters
  studentList: any[] = [];
  feeMainList: any[] = [];
  feeMasterList: any[] = [];
  instituteList: any[] = [];
  campusList: any[] = [];
  filteredCampusList: any[] = [];
  courseList: any[] = [];
  yearList: any[] = [];
  societyList: any[] = [];


  private api = 'http://127.0.0.1:8000'; // adjust if needed

  constructor(private http: HttpClient, private feeService: StudentFeeService) {}

  ngOnInit(): void {
    this.loadFees();
    this.loadMasters();
  }

  // ---- CRUD ----
  loadFees() {
    this.feeService.getAll().subscribe({
      next: (rows) => this.feeList = rows || [],
      error: (e) => console.error('Load fees failed', e)
    });
  }

saveFee(form: NgForm) {
  if (!form.valid) {
    console.log('Invalid fields:', form.controls);

    // Optionally log which ones are invalid for clarity
    Object.keys(form.controls).forEach(key => {
      const control = form.controls[key];
      if (control.invalid) {
        console.warn(`Field "${key}" is invalid →`, control.errors);
      }
    });

    alert('Please fill all required fields');
    return;
  }

  const id = this.fee?.student_fee_id;

  const req$ = (this.editing && id)
    ? this.feeService.update(id, this.fee)
    : this.feeService.create(this.fee);

  req$.subscribe({
    next: () => {
      alert(this.editing ? 'Updated successfully!' : 'Saved successfully!');
      this.loadFees();
      this.resetForm(form);
    },
    error: (e) => {
      console.error(' Save failed:', e);
      alert('Save failed: ' + (e?.error?.detail || e.message));
    }
  });
}

  editFee(row: any) {
    this.fee = { ...row };
    this.onInstituteChange(this.fee.inst_id);
    this.editing = true;
  }

  deleteFee(id: number) {
    if (!confirm('Delete this record?')) return;
    this.feeService.delete(id).subscribe({
      next: () => { alert('Deleted successfully!'); this.loadFees(); },
      error: (e) => alert('Delete failed: ' + (e?.error?.detail || e.message))
    });
  }

  viewFee(row: any) {
    this.selectedFee = row;
    const modal = new (window as any).bootstrap.Modal(document.getElementById('feeViewModal'));
    modal.show();
  }

  resetForm(form: NgForm) {
    form.resetForm();
    this.fee = this.emptyFee();
    this.filteredCampusList = [];
    this.editing = false;
  }

  emptyFee() {
    return {
      // PK: student_fee_id assigned by backend
      student_id: null as number | null,
      fee_main_master_id: null as number | null,
      fee_id: null as number | null,
      inst_id: null as number | null,
      school_id: null as number | null,
      campus_id: null as number | null,
      course_id: null as number | null,
      course_fee: 0.00,
      fee_conc: 0.00,
      student_fee: 0.00,
      term_number: 1,
      term_amount: 0.00,
      term_duedate: null as string| null,
      term_due_amount: 0.00,
      fine: 0.00,
      year_id: 0,
      currency_id: 0,
      max_term: 2,
      student_status: 'Active',
      society_id: null as number | null,
      gstpercent: 0.00,
      gsttype: ''
    };
  }

  // ---- Masters ----
  loadMasters() {
    // use existing endpoints from your project; adjust paths if different
    this.http.get<any[]>(`${this.api}/students/`).subscribe(d => this.studentList = d || []);
    this.http.get<any[]>(`${this.api}/feemainmaster/`).subscribe(d => this.feeMainList = d || []);
    this.http.get<any[]>(`${this.api}/feemaster/`).subscribe(d => this.feeMasterList = d || []);
    this.http.get<any[]>(`${this.api}/institutes/`).subscribe(d => this.instituteList = d || []);
    this.http.get<any[]>(`${this.api}/campus/`).subscribe(d => this.campusList = d || []);
    this.http.get<any[]>(`${this.api}/courses/`).subscribe(d => this.courseList = d || []);
    this.http.get<any[]>(`${this.api}/years/`).subscribe(d => this.yearList = d || []);
    this.http.get<any[]>(`${this.api}/societies/`).subscribe(d => this.societyList = d || []);
  }

onInstituteChange(instId: number | null) {
  if (!instId) {
    this.filteredCampusList = [];
    this.fee.campus_id = null;
    return;
  }

  this.filteredCampusList = this.campusList.filter(c => c.inst_id === instId);


  if (!this.filteredCampusList.some(c => c.campus_id === this.fee.campus_id)) {
    this.fee.campus_id = null;
  }
}


}
