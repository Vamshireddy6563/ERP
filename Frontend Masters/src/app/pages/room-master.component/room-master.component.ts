
import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClientModule } from '@angular/common/http';
import { RoomMasterService } from '../../services/room-master.service';
import { Room } from '../../model/room.model';

@Component({
  selector: 'app-room-master',
  standalone: true,
  imports: [CommonModule, FormsModule, HttpClientModule],
  templateUrl: './room-master.component.html',
  styleUrls: ['./room-master.component.css'],
  providers: [RoomMasterService]
})
export class RoomMasterComponent implements OnInit {
  room: Room = {
    room_name: '',
    room_no: '',
    floor_id: null,
    hostel_id: null,
    campus_id: null,
    student_code: null,
    student_info: null
  };

  rooms: Room[] = [];
  floors: any[] = [];
  hostels: any[] = [];
  campuses: any[] = [];

  // filtered lists when a hostel is selected
  filteredFloors: any[] = [];
  filteredCampuses: any[] = [];

  isEditing = false;
  selectedRoom: Room | null = null;

  constructor(private roomService: RoomMasterService) {}

  ngOnInit(): void {
    
    this.loadhostel();
    this.loadfloors();
    this.loadcampuses();
    this.getRooms();
    
  }

  loadhostel() {
    this.roomService.getHostels().subscribe(res => {
      this.hostels = res;
    });
  }

  loadfloors() {
    this.roomService.getFloors().subscribe(res => {
      this.floors = res;
    });
  }

  loadcampuses() {
    this.roomService.getCampuses().subscribe(res => {
      this.campuses = res;
    });
  }

  getRooms() {
    this.roomService.getAll().subscribe({
      next: data => this.rooms = data,
      error: err => console.error('Error fetching rooms', err)
    });
  }

  saveRoom() {
    // basic validation
    if (!this.room.room_name?.trim() || !this.room.room_no?.trim()) {
      alert('Please enter Room Name and Room No');
      return;
    }

    if (this.isEditing && this.room.room_id) {
      this.roomService.update(this.room.room_id, this.room).subscribe({
        next: () => {
          alert('Room updated successfully!');
          this.resetForm();
          this.getRooms();
        },
        error: err => console.error('Error updating room', err)
      });
    } else {
      this.roomService.create(this.room).subscribe({
        next: () => {
          alert('Room added successfully!');
          this.resetForm();
          this.getRooms();
        },
        error: err => console.error('Error adding room', err)
      });
    }
  }

  editRoom(r: Room) {
    this.room = { ...r }; // shallow copy
    // update filtered lists to match room.hostel_id
    if (this.room.hostel_id) {
      this.filteredFloors = this.floors.filter(f => f.hostel_id === this.room.hostel_id);
      this.filteredCampuses = this.campuses.filter(c => c.hostel_id === this.room.hostel_id);
    }
    this.isEditing = true;
  }

  viewRoom(r: Room) {
    this.selectedRoom = r;
  }

  deleteRoom(id?: number) {
    if (!id) return;
    if (!confirm('Are you sure you want to delete this room?')) return;

    this.roomService.delete(id).subscribe({
      next: () => {
        alert('Room deleted successfully!');
        this.getRooms();
      },
      error: err => console.error('Error deleting room', err)
    });
  }

  resetForm() {
    this.room = {
      room_name: '',
      room_no: '',
      floor_id: null,
      hostel_id: null,
      campus_id: null,
      student_code: null,
      student_info: null
    };
    this.isEditing = false;
    this.filteredFloors = this.floors;
    this.filteredCampuses = this.campuses;
    this.selectedRoom = null;
  }
}