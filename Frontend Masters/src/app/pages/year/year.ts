import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, NgForm } from '@angular/forms';
import { YearService } from '../../services/year.service';
import { Year } from '../../model/year.model';

@Component({
  selector: 'app-year',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './year.html',
  styleUrls: ['./year.css']
})
export class year implements OnInit {
  year: Year = {
    year_type: 0,
    year_name: '',
    year_start: '',
    year_end: '',
    student_year: '',
    current_year: 0,
    year_code: ''
  };

  years: Year[] = [];
  selectedYear: Year | null = null;
  edit_year_info: Partial<Year> | null = null;

  filter = {
    year_type: '',
    current_year: '',
    search: ''
  };

  constructor(private yearService: YearService) {}

  ngOnInit(): void {
    this.loadYears();
  }

  private getYearId(row: any): number | null {
    if (!row) return null;
    return (row.year_id ?? row.id ?? null) as number | null;
  }

  private toISODate(d: string | null | undefined): string {
    if (!d) return '';
    return d.toString().split('T')[0];
  }

  loadYears(): void {
    this.yearService.getYears().subscribe({
      next: (res) => (this.years = res || []),
      error: (err) => console.error('Error fetching years:', err),
    });
  }

  saveYear(form?: NgForm): void {
    const payload: Year = {
      ...this.year,
      year_type: Number(this.year.year_type),
      current_year: Number(this.year.current_year),
      year_start: this.toISODate(this.year.year_start),
      year_end: this.toISODate(this.year.year_end),
    };

    this.yearService.addYear(payload).subscribe({
      next: () => {
        this.loadYears();
        this.resetForm();
        alert('Year added successfully!');
        form?.resetForm({ year_type: 0, current_year: 0 });
      },
      error: (err) => console.error('Error adding year:', err),
    });
  }

  resetForm(): void {
    this.year = {
      year_type: 0,
      year_name: '',
      year_start: '',
      year_end: '',
      student_year: '',
      current_year: 0,
      year_code: ''
    };
  }

  viewYear(y: Year): void {
    this.selectedYear = y;
  }

  editYear(y: Year): void {
    this.edit_year_info = {
      ...y,
      year_start: this.toISODate(y.year_start),
      year_end: this.toISODate(y.year_end),
    };
  }

  updateYear(): void {
    const id = this.getYearId(this.edit_year_info);
    if (!id) {
      alert('Invalid year selected!');
      return;
    }

    const payload = {
      ...this.edit_year_info,
      year_type: Number(this.edit_year_info?.year_type),
      current_year: Number(this.edit_year_info?.current_year),
      year_start: this.toISODate(this.edit_year_info?.year_start as string),
      year_end: this.toISODate(this.edit_year_info?.year_end as string),
    };

    if (confirm('Are you sure you want to update this year?')) {
      this.yearService.updateYear(id, payload).subscribe({
        next: () => {
          this.loadYears();
          this.cancelEdit();
          alert('Year updated successfully!');
        },
        error: (err) => console.error('Error updating year:', err),
      });
    }
  }

  cancelEdit(): void {
    this.edit_year_info = null;
  }

  deleteYear(row: Year): void {
    const id = this.getYearId(row);
    if (!id) {
      alert('Invalid year selected!');
      return;
    }

    if (confirm('Are you sure you want to delete this year?')) {
      this.yearService.deleteYear(id).subscribe({
        next: () => {
          this.loadYears();
          alert('Year deleted successfully!');
        },
        error: (err) => console.error('Error deleting year:', err),
      });
    }
  }

  filteredYears(): Year[] {
    return this.years.filter(y => {
      if (this.filter.year_type !== '' && String(y.year_type) !== this.filter.year_type) {
        return false;
      }
      if (this.filter.current_year !== '' && String(y.current_year) !== this.filter.current_year) {
        return false;
      }
      if (this.filter.search) {
        const term = this.filter.search.toLowerCase();
        if (!y.year_name.toLowerCase().includes(term) && !y.year_code.toLowerCase().includes(term)) {
          return false;
        }
      }
      return true;
    });
  }

  resetFilters(): void {
    this.filter = {
      year_type: '',
      current_year: '',
      search: ''
    };
  }
}
