import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, NgForm } from '@angular/forms';
import { CampusService } from '../../services/campus.service';

export interface Campus {
  id?: number;
  campus_name: string;
  campus_shortcode: string;
  campus_incharge?: string;
  campus_city: string;
  campus_address: string;
  campus_phone: string;
  campus_email: string;
  inst_id: number;
  remarks?: string;
}

@Component({
  selector: 'app-campus',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './campus.html',
  styleUrls: ['./campus.css']
})
export class CampusComponent implements OnInit {

  campus: Campus = {
    campus_name: '',
    campus_shortcode: '',
    campus_incharge: '',
    campus_city: '',
    campus_address: '',
    campus_phone: '',
    campus_email: '',
    inst_id: 0,
    remarks: ''
  };

  campuses: Campus[] = [];
  selectedCampus: Campus | null = null;
  edit_campus_info: Partial<Campus> | null = null;

  // ✅ Extended filter with city and institute_id
  filter = {
    search: '',
    city: '',
    inst_id: ''
  };

  constructor(private campusService: CampusService) {}

  ngOnInit(): void {
    this.loadCampuses();
  }

  // Load all campuses
  loadCampuses(): void {
    this.campusService.getCampuses().subscribe({
      next: (res) => this.campuses = res || [],
      error: (err) => console.error('Error fetching campuses:', err)
    });
  }

  // Add campus
  saveCampus(form?: NgForm): void {
    if (form?.invalid) return;

    this.campusService.addCampus(this.campus).subscribe({
      next: () => {
        alert('Campus added successfully!');
        this.loadCampuses();
        this.resetForm();
        form?.resetForm();
      },
      error: (err) => console.error('Error adding campus:', err)
    });
  }

  // Reset form
  resetForm(): void {
    this.campus = {
      campus_name: '',
      campus_shortcode: '',
      campus_incharge: '',
      campus_city: '',
      campus_address: '',
      campus_phone: '',
      campus_email: '',
      inst_id: 0,
      remarks: ''
    };
  }

  // View campus
  viewCampus(c: Campus): void {
    this.selectedCampus = c;
  }

  // Edit campus
  editCampus(c: Campus): void {
    this.edit_campus_info = { ...c };
  }

  // Update campus
  updateCampus(): void {
    if (!this.edit_campus_info?.id) {
      alert('Invalid campus selected!');
      return;
    }

    this.campusService.updateCampus(this.edit_campus_info.id, this.edit_campus_info).subscribe({
      next: () => {
        alert('Campus updated successfully!');
        this.loadCampuses();
        this.cancelEdit();
      },
      error: (err) => console.error('Error updating campus:', err)
    });
  }

  // Cancel edit
  cancelEdit(): void {
    this.edit_campus_info = null;
  }

  // Delete campus
  deleteCampus(c: Campus): void {
    if (!c.id) return;
    if (confirm('Are you sure you want to delete this campus?')) {
      this.campusService.deleteCampus(c.id).subscribe({
        next: () => {
          alert('Campus deleted successfully!');
          this.loadCampuses();
        },
        error: (err) => console.error('Error deleting campus:', err)
      });
    }
  }

  // Filtered campuses
  filteredCampuses(): Campus[] {
    return this.campuses.filter(c =>
      (!this.filter.search ||
        c.campus_name.toLowerCase().includes(this.filter.search.toLowerCase()) ||
        c.campus_city.toLowerCase().includes(this.filter.search.toLowerCase()) ||
        c.campus_shortcode.toLowerCase().includes(this.filter.search.toLowerCase())
      ) &&
      (!this.filter.city || c.campus_city.toLowerCase().includes(this.filter.city.toLowerCase())) &&
      (!this.filter.inst_id || c.inst_id === +this.filter.inst_id)
    );
  }

  // Reset filters
  resetFilters(): void {
    this.filter = { search: '', city: '', inst_id: '' };
  }
}
