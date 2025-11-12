import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, NgForm } from '@angular/forms';
import { HostelService } from '../../services/hostel.service';
import { Hostel } from '../../model/hostel.model';

@Component({
  selector: 'app-hostel',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './hostel.html',
  styleUrls: ['./hostel.css']
})
export class HostelComponent implements OnInit {
  hostels: Hostel[] = [];
  hostel: Hostel = {
    hostel_name: '',
    hostel_shortcode: '',
    hostel_city: '',
    hostel_address: '',
    society_id: 0
  };

  edit_hostel_info: Partial<Hostel> | null = null;
  selectedHostel: Hostel | null = null;

  // Filters
  filter = {
    search: '',
    city: '',
    society_id: ''
  };

  constructor(private hostelService: HostelService) {}

  ngOnInit(): void {
    this.loadHostels();
  }

  loadHostels(): void {
    this.hostelService.getHostels().subscribe({
      next: (res) => (this.hostels = res || []),
      error: (err) => console.error('Error fetching hostels:', err),
    });
  }

  saveHostel(form: NgForm): void {
    this.hostelService.addHostel(this.hostel).subscribe({
      next: () => {
        this.loadHostels();
        this.resetForm();
        alert('Hostel added successfully!');
        form.resetForm();
      },
      error: (err) => console.error('Error adding hostel:', err),
    });
  }

  resetForm(): void {
    this.hostel = {
      hostel_name: '',
      hostel_shortcode: '',
      hostel_city: '',
      hostel_address: '',
      society_id: 0
    };
  }

  viewHostel(h: Hostel): void {
    this.selectedHostel = h;
  }

  editHostel(h: Hostel): void {
    this.edit_hostel_info = { ...h };
  }

  updateHostel(): void {
    if (!this.edit_hostel_info?.id) {
      alert('Invalid hostel selected!');
      return;
    }

    if (confirm('Are you sure you want to update this hostel?')) {
      this.hostelService.updateHostel(this.edit_hostel_info.id, this.edit_hostel_info).subscribe({
        next: () => {
          this.loadHostels();
          this.cancelEdit();
          alert('Hostel updated successfully!');
        },
        error: (err) => console.error('Error updating hostel:', err),
      });
    }
  }

  cancelEdit(): void {
    this.edit_hostel_info = null;
  }

  deleteHostel(h: Hostel): void {
    if (!h.id) return;

    if (confirm('Are you sure you want to delete this hostel?')) {
      this.hostelService.deleteHostel(h.id).subscribe({
        next: () => {
          this.loadHostels();
          alert('Hostel deleted successfully!');
        },
        error: (err) => console.error('Error deleting hostel:', err),
      });
    }
  }

  filteredHostels(): Hostel[] {
    return this.hostels.filter(h => {
      if (this.filter.city && !h.hostel_city.toLowerCase().includes(this.filter.city.toLowerCase())) return false;
      if (this.filter.society_id && String(h.society_id) !== this.filter.society_id) return false;
      if (this.filter.search) {
        const term = this.filter.search.toLowerCase();
        if (!h.hostel_name.toLowerCase().includes(term) && !h.hostel_shortcode.toLowerCase().includes(term)) return false;
      }
      return true;
    });
  }

  resetFilters(): void {
    this.filter = { search: '', city: '', society_id: '' };
  }
}
