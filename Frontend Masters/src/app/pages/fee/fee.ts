import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, NgForm } from '@angular/forms';
import { FeeService } from '../../services/fee.service';
import { Fee } from '../../model/fee.model';

@Component({
  selector: 'app-fee',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './fee.html',
  styleUrls: ['./fee.css']
})
export class FeeComponent implements OnInit {

  // ---------- Form Models ----------
  fee = {
    fee_main_master_id: 0,
    fee_name: '',
    fee_shortcode: '',
    concession: false,
    fine_applied: false,
    refundable: false,
    is_material: false,
    feesociety_id: 0,
    feegst: 0,
    feegstcat: ''
  };

  // ---------- Data Lists ----------
  fees: Fee[] = [];
  feeMainMasters: any[] = [];
  societies: any[] = [];

  // ---------- Edit & View ----------
  edit_fee_info: any = null;
  selectedFee: Fee | null = null;

  // ---------- Filter ----------
  filter = { search: '' };

  constructor(private feeService: FeeService) {}

  ngOnInit(): void {
    this.loadFees();
    this.loadSocieties();
    this.loadFeeMainMasters();
  }

  /** Load Fees */
  loadFees(): void {
    this.feeService.getFees().subscribe({
      next: (res: any) => {
        this.fees = Array.isArray(res) ? res : res.data || [];
        console.log('Fees loaded:', this.fees);
      },
      error: (err: any) => console.error('❌ Error loading fees:', err),
    });
  }

  /** Load Fee Main Masters */
  loadFeeMainMasters(): void {
    this.feeService.getFeeMainMasters().subscribe({
      next: (res: any[]) => this.feeMainMasters = res || [],
      error: (err: any) => console.error('❌ Error loading fee main masters:', err),
    });
  }

  /** Load Societies */
  loadSocieties(): void {
    this.feeService.getSocieties().subscribe({
      next: (res: any[]) => this.societies = res || [],
      error: (err: any) => console.error('❌ Error loading societies:', err),
    });
  }

  /** Add Fee */
  saveFee(form: NgForm): void {
    const payload: Fee = {
      fee_main_master_id: Number(this.fee.fee_main_master_id),
      fee_name: this.fee.fee_name,
      fee_shortcode: this.fee.fee_shortcode,
      concession: this.fee.concession ? 1 : 0,
      fine_applied: this.fee.fine_applied ? 1 : 0,
      refundable: this.fee.refundable ? 1 : 0,
      is_material: this.fee.is_material ? 1 : 0,
      feesociety_id: Number(this.fee.feesociety_id),
      feegst: this.fee.feegst,
      feegstcat: this.fee.feegstcat
    };

    this.feeService.addFee(payload).subscribe({
      next: () => {
        alert('✅ Fee added successfully!');
        this.loadFees();
        form.resetForm({
          concession: false,
          fine_applied: false,
          refundable: false,
          is_material: false
        });
      },
      error: (err: any) => console.error('❌ Error adding Fee:', err),
    });
  }

  /** Edit Fee */
 editFee(f: Fee): void {
  this.edit_fee_info = { ...f };
  console.log('Editing Fee:', this.edit_fee_info);
}


  /** Update Fee */
 updateFee(): void {
  if (!this.edit_fee_info?.fee_master_id) return;

  const payload: Partial<Fee> = {
    fee_main_master_id: Number(this.edit_fee_info.fee_main_master_id),
    fee_name: this.edit_fee_info.fee_name,
    fee_shortcode: this.edit_fee_info.fee_shortcode,
    concession: this.edit_fee_info.concession ? 1 : 0,
    fine_applied: this.edit_fee_info.fine_applied ? 1 : 0,
    refundable: this.edit_fee_info.refundable ? 1 : 0,
    is_material: this.edit_fee_info.is_material ? 1 : 0,
    feesociety_id: Number(this.edit_fee_info.feesociety_id),
    feegst: this.edit_fee_info.feegst,
    feegstcat: this.edit_fee_info.feegstcat
  };

  const id = Number(this.edit_fee_info.fee_master_id);
  console.log('Fee ID being updated:', id);

  this.feeService.updateFee(id, payload).subscribe({
    next: () => {
      alert('✅ Fee updated successfully!');
      this.loadFees();
      this.edit_fee_info = null;
    },
    error: (err: any) => console.error('❌ Error updating Fee:', err),
  });
}


  /** Cancel Edit */
  cancelEdit(): void {
    this.edit_fee_info = null;
  }

  /** Delete Fee */
 deleteFee(fee: Fee): void {
  if (!fee.fee_master_id) {
    console.error('❌ Missing fee_master_id for deletion:', fee);
    return;
  }

  if (confirm('Are you sure you want to delete this fee?')) {
    console.log('🗑️ Deleting Fee ID:', fee.fee_master_id);

    this.feeService.deleteFee(fee.fee_master_id).subscribe({
      next: () => {
        console.log('✅ Fee deleted successfully');
        this.loadFees(); // Refresh list
      },
      error: (err) => {
        console.error('❌ Error deleting Fee:', err);
      }
    });
  }
}

  /** Filtered Fees for search */
  filteredFees(): Fee[] {
    const term = (this.filter.search || '').toLowerCase();
    return (this.fees || []).filter(f =>
      f.fee_name.toLowerCase().includes(term) ||
      f.fee_shortcode.toLowerCase().includes(term) ||
      (f.fee_main_master_id && f.fee_main_master_id.toString().includes(term))
    );
  }

  /** Reset filter */
  resetFilters(): void {
    this.filter.search = '';
  }

  /** View Fee Details */
  viewFee(f: Fee): void {
    this.selectedFee = f;
  }
}
