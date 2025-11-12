import { CommonModule } from '@angular/common';
import { Component, OnInit } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { FeeDetailsService } from '../../services/feestructure.service';
import { FeeStructure } from '../../model/Feestructure.model';

@Component({
  selector: 'app-feestructure',
  imports: [CommonModule,FormsModule],
  templateUrl: './feestructure.html',
  styleUrl: './feestructure.css'
})
export class Feestructure  {
  feeModel: any={
      fee_main_master_id: 0,
      fee_master_id: 0,
      course_id: 0,
      campus_id: 0,
      adm_cat_id: 0,
      currency_id: 0,
      academic_year_id: 0,
      terms: '',
      amount: 0,
      max_conc: 0,
      inst_id: 0,
      fsociety_id: 0,
      feetax: 0,

  }

  feeList: FeeStructure[] = [];
  fee: FeeStructure = this.createEmptyFee();
  editingId: number | null = null;
  
  selectedFee: any = null;
  
  filteredCampuses: any[] = [];
  filteredCourses: any[] = [];



  feemain: any[] = [];
  feemaster: any[] = [];
  courses: any[] = [];
  institutes: any[] = [];
  campuses: any[] = [];
  society: any[]= [];
  

  constructor(private feeService: FeeDetailsService) {}

  ngOnInit(): void {
    this.loadfeemain();
    this.loadfeemaster();
    this.loadsociety();
    this.loadInstitutes();
    this.loadCampuses();
    this.loadFeeStructures();
    this.loadCourses();
  }


   loadfeemain() {
    this.feeService.getAllFees().subscribe(res => {
      this.feemain = res;
    });
  }
  
   loadfeemaster() {
    this.feeService.getAlll().subscribe(res => {
      this.feemaster = res;
    });
  }

   loadCourses() {
    this.feeService.getCourses().subscribe(res => {
      this.courses = res;
    });
  }

    loadsociety() {
    this.feeService.getSocieties().subscribe(res => {
      this.society = res;
    });
  }







   loadInstitutes() {
    this.feeService.getInstitutes().subscribe(res => {
      this.institutes = res;
    });
  }





  
   loadCampuses() {
    this.feeService.getCampuses().subscribe(res => {
      this.campuses = res;
    });
  }

  onCourseChange(event: any) {
    const course_Id = +event.target.value;
    this.filteredCourses = this.courses.filter(c => c.course_id === course_Id);
    this.feeModel.course_id = '';
  }

  onInstituteChange(event: any) {
    const instId = +event.target.value;
    this.filteredCampuses = this.campuses.filter(c => c.inst_id === instId);
    this.feeModel.campus_id = '';
  }

viewFeeStructure(fee: any) {
  this.selectedFee = fee;
}










  /** Load all records */
  loadFeeStructures(): void {
    this.feeService.getAll().subscribe({
      next: (data) => (this.feeList = data),
      error: (err) => console.error('Error loading fee structures:', err),
    });
  }

  /** Create empty model */
  createEmptyFee(): FeeStructure {
    return {
      fee_main_master_id: 0,
      fee_master_id: 0,
      course_id: 0,
      campus_id: 0,
      adm_cat_id: 0,
      currency_id: 0,
      academic_year_id: 0,
      terms: '',
      amount: 0,
      max_conc: 0,
      inst_id: 0,
      fsociety_id: 0,
      feetax: 0,
    };
  }

  /** Save or update */
  onSubmit(): void {
     console.log('📤 Submitting Fee Structure Data:', this.fee);
    
    if (this.editingId) {
      this.feeService.update(this.editingId, this.fee).subscribe({
        next: () => {
          this.loadFeeStructures();
          this.onReset();
        },
        error: (err) => console.error('Error updating:', err),
      });
    } else {
      

      this.feeService.create(this.fee).subscribe({
        next: () => {
          this.loadFeeStructures();
          this.onReset();
        },
        error: (err) => console.error('Error creating:', err),
      });
    }
  }

  /** Edit existing */
  onEdit(fee: FeeStructure): void {
    this.fee = { ...fee };
    this.editingId = fee.id!;
  }

  /** View details */
  onView(fee: FeeStructure): void {
    alert(`
      Fee Structure ID: ${fee.id}
      Terms: ${fee.terms}
      Amount: ${fee.amount}
      Fee Tax: ${fee.feetax}%
    `);
  }

  /** Delete record */
  onDelete(id: number | undefined): void {
    if (!id) return;
    if (confirm('Are you sure you want to delete this record?')) {
      this.feeService.delete(id).subscribe({
        next: () => this.loadFeeStructures(),
        error: (err) => console.error('Error deleting:', err),
      });
    }
  }

  /** Reset form */
  onReset(): void {
    this.fee = this.createEmptyFee();
    this.editingId = null;
  }



}