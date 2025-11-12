import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, NgForm } from '@angular/forms';
import { InstituteService } from '../../services/institute.service';

interface Institute {
  id?: number;
  institute_name: string;
  short_code: string;
}

@Component({
  selector: 'app-institute',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './institute.html',
  styleUrls: ['./institute.css']
})
export class InstituteComponent implements OnInit {
  institute: Institute = {
    institute_name: '',
    short_code: ''
  };

  institutes: Institute[] = [];
  selectedInstitute: Institute | null = null;
  edit_institute_info: Partial<Institute> | null = null;

  filter = {
    search: ''
  };

  constructor(private instituteService: InstituteService) {}

  ngOnInit(): void {
    this.loadInstitutes();
  }

  loadInstitutes(): void {
    this.instituteService.getInstitutes().subscribe({
      next: (res) => (this.institutes = res || []),
      error: (err) => console.error('Error fetching institutes:', err),
    });
  }

  saveInstitute(form: NgForm): void {
    this.instituteService.addInstitute(this.institute).subscribe({
      next: () => {
        this.loadInstitutes();
        this.resetForm();
        alert('Institute added successfully!');
        form.resetForm();
      },
      error: (err) => console.error('Error adding institute:', err),
    });
  }

  resetForm(): void {
    this.institute = {
      institute_name: '',
      short_code: ''
    };
  }

  viewInstitute(inst: Institute): void {
    this.selectedInstitute = inst;
  }

  editInstitute(inst: Institute): void {
    this.edit_institute_info = { ...inst };
  }

  updateInstitute(): void {
    if (!this.edit_institute_info?.id) {
      alert('Invalid institute selected!');
      return;
    }

    if (confirm('Are you sure you want to update this institute?')) {
      this.instituteService.updateInstitute(this.edit_institute_info.id, this.edit_institute_info).subscribe({
        next: () => {
          this.loadInstitutes();
          this.cancelEdit();
          alert('Institute updated successfully!');
        },
        error: (err) => console.error('Error updating institute:', err),
      });
    }
  }

  cancelEdit(): void {
    this.edit_institute_info = null;
  }

  deleteInstitute(inst: Institute): void {
    if (!inst.id) {
      alert('Invalid institute selected!');
      return;
    }

    if (confirm('Are you sure you want to delete this institute?')) {
      this.instituteService.deleteInstitute(inst.id).subscribe({
        next: () => {
          this.loadInstitutes();
          alert('Institute deleted successfully!');
        },
        error: (err) => console.error('Error deleting institute:', err),
      });
    }
  }

  filteredInstitutes(): Institute[] {
    return this.institutes.filter(i => {
      if (this.filter.search) {
        const term = this.filter.search.toLowerCase();
        return (
          i.institute_name.toLowerCase().includes(term) ||
          i.short_code.toLowerCase().includes(term)
        );
      }
      return true;
    });
  }

  resetFilters(): void {
    this.filter.search = '';
  }
}
