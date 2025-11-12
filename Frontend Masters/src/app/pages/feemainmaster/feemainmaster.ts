import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, NgForm } from '@angular/forms';
import { FeeMainService } from '../../services/fee-main.service';
import { FeeMain } from '../../model/feemain.model';

@Component({
  selector: 'app-feemainmaster',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './feemainmaster.html',
  styleUrls: ['./feemainmaster.css']
})
export class FeemainmasterComponent implements OnInit {

  /** Form model for Add */
  fee: FeeMain = {
    main_fee_name: '',
    fee_code: '',
    one_time_fee: false,
    partial_fee_allowed: false,
    transferable: false
  };

  /** List of Fee Main records */
  fees: FeeMain[] = [];

  /** For Edit form */
  edit_info: FeeMain | null = null;

  /** For View Modal */
  selectedFee: FeeMain | null = null;

  /** For search filter */
  filter = { search: '' };

  constructor(private feeMainService: FeeMainService) {}

  ngOnInit(): void {
    this.loadFees();
  }

  /** Load all Fee Main records */
  loadFees(): void {
    this.feeMainService.getFees().subscribe({
      next: (res) => (this.fees = res || []),
      error: (err) => console.error('❌ Error fetching Fee Mains:', err),
    });
  }

  /** Save new Fee Main */
  saveFeeMain(form: NgForm): void {
    if (!this.fee.main_fee_name || !this.fee.fee_code) {
      alert('⚠️ Please fill in all required fields!');
      return;
    }

    this.feeMainService.addFee(this.fee).subscribe({
      next: () => {
        alert('✅ Fee Main added successfully!');
        this.loadFees();
        this.resetForm(form);
      },
      error: (err) => console.error('❌ Error adding Fee Main:', err),
    });
  }

  /** Reset form */
  resetForm(form?: NgForm): void {
    form?.resetForm({
      main_fee_name: '',
      fee_code: '',
      one_time_fee: false,
      partial_fee_allowed: false,
      transferable: false
    });
    this.edit_info = null;
  }

  /** Enter edit mode */
  editFeeMain(f: FeeMain): void {
    this.edit_info = { ...f };
  }

  /** Cancel edit mode */
  // cancelEdit(form?: NgForm): void {
  //   this.resetForm(form);
  // }
/** Cancel edit mode */
cancelEdit(): void {
  this.edit_info = null;
}

  /** Update Fee Main record */
  updateFeeMain(): void {
    if (!this.edit_info?.fee_main_master_id) {
      alert('⚠️ Invalid record selected!');
      return;
    }

    this.feeMainService.updateFee(this.edit_info.fee_main_master_id, this.edit_info).subscribe({
      next: () => {
        alert('✅ Fee Main updated successfully!');
        this.loadFees();
        this.cancelEdit();
      },
      error: (err) => console.error('❌ Error updating Fee Main:', err),
    });
  }

  /** Delete Fee Main */
  deleteFeeMain(f: FeeMain): void {
    if (!f.fee_main_master_id) return;
    if (!confirm('Are you sure you want to delete this record?')) return;

    this.feeMainService.deleteFee(f.fee_main_master_id).subscribe({
      next: () => {
        alert('🗑️ Fee Main deleted successfully!');
        this.loadFees();
      },
      error: (err) => console.error('❌ Error deleting Fee Main:', err),
    });
  }

  /** Open view modal */
  viewFeeMain(f: FeeMain): void {
    this.selectedFee = f;
  }

  /** Filter Fee Main list */
  filteredFees(): FeeMain[] {
    const term = this.filter.search.toLowerCase();
    return this.fees.filter(f =>
      f.main_fee_name.toLowerCase().includes(term) ||
      f.fee_code.toLowerCase().includes(term) ||
      (f.fee_main_master_id && f.fee_main_master_id.toString().includes(term))
    );
  }

  /** Reset search */
  resetFilters(): void {
    this.filter.search = '';
  }
}
