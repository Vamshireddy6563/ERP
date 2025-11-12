// import { Component } from '@angular/core';

// @Component({
//   selector: 'app-floormaster',
//   imports: [],
//   templateUrl: './floormaster.html',
//   styleUrl: './floormaster.css'
// })
// export class Floormaster {

// }

import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClientModule } from '@angular/common/http';
import { FloorMasterService } from '../../services/floor-master.service';

@Component({
  selector: 'app-floor-master',
  standalone: true,
  imports: [CommonModule, FormsModule, HttpClientModule],
  templateUrl: './floormaster.html',
  styleUrls: ['./floormaster.cs'],
  providers: [FloorMasterService]
})
export class FloorMaster implements OnInit {

  floor = {
    id: 0,
    floorname: '',
    floorcode: '',
    hostel_id: '',
    campus_id: ''
  };

  floorList: any[] = [];
  hostel: any[] = [];
  campuses: any[] = [];
  filteredCampuses: any[] = [];
  isEditing = false;
  selectedFloor: any = null;

  constructor(private floorService: FloorMasterService) {}

  ngOnInit(): void {
    
    this.loadhostel();
    this.loadCampuses();
    this.getFloors();
  }
  loadhostel() {
    this.floorService.getHostels().subscribe(res => {
      this.hostel = res;
    });
  }
   loadCampuses() {
    this.floorService.getCampuses().subscribe(res => {
      this.campuses = res;
    });
  }
   onInstituteChange(event: any) {
    const instId = +event.target.value;
    this.filteredCampuses = this.campuses.filter(c => c.hostel_id === instId);
    this.floor.campus_id = '';
    
  }

  getFloors() {
    this.floorService.getAll().subscribe({
      next: (data) => (this.floorList = data),
      error: (err) => console.error('Error fetching floors', err),
    });
  }

  saveFloor() {
     console.log('Updating floor with ID:', this.floor.id, this.floor);
    if (this.isEditing) {
      this.floorService.update(this.floor.id, this.floor).subscribe({
        next: () => {
          alert('Floor updated successfully!');
          this.resetForm();
          this.getFloors();
        },
        error: (err) => console.error('Error updating floor:', err),
      });
    } else {
      this.floorService.create(this.floor).subscribe({
        next: () => {
          alert('Floor added successfully!');
          this.resetForm();
          this.getFloors();
        },
        error: (err) => console.error('Error adding floor:', err),
      });
    }
  }

  editFloor(floor: any) {
    this.floor = { ...floor };
    this.isEditing = true;
    console.log('Editing floor:', this.floor);
  }

  viewFloor(floor: any) {
    this.selectedFloor = floor;
  }

  deleteFloor(id: number) {
    if (confirm('Are you sure you want to delete this floor?')) {
      this.floorService.delete(id).subscribe({
        next: () => {
          alert('Floor deleted successfully!');
          this.getFloors();
        },
        error: (err) => console.error('Error deleting floor:', err),
      });
    }
  }

  resetForm() {
    this.floor = { id: 0, floorname: '', floorcode: '', hostel_id: '', campus_id: '' };
    this.isEditing = false;
  }
}
