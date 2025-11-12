
import { Component, OnInit } from '@angular/core';
import { Vehicle } from '../../model/vehicle.model';
import { VehicleService } from '../../services/vehicle.service';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-vehicle-master',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './vehiclemaster.html',
})
export class VehicleMaster implements OnInit {
  institutes: any[] = [];
  filteredCampuses: any[] = [];
  campuses: any[] = [];
  vehicleList: Vehicle[] = [];
  vehicle: Vehicle = this.getEmptyVehicle();
  isEditing = false;

  constructor(private vehicleService: VehicleService) {}

  ngOnInit(): void {
    this.loadInstitutes();
    this.loadVehicles();
  }

  loadInstitutes() {
    this.vehicleService.getInstitutes().subscribe(res => {
      this.institutes = res;
    });
  }
   onInstituteChange(event: any) {
    const instId = +event.target.value;
    this.filteredCampuses = this.campuses.filter(c => c.inst_id === instId);
    
  }

  getEmptyVehicle(): Vehicle {
    return {
      vehicle_no: '',
      device_imei: '',
      inst_id: '',
      vehicle_regno: '',
      busno: '',
      busroute: '',
      embedtag: ''
    };
  }

  loadVehicles(): void {
    this.vehicleService.getAll().subscribe({
      next: (res) => (this.vehicleList = res),
      error: (err) => console.error('Error loading vehicles', err),
    });
  }

  saveVehicle(): void {
    console.log('Saving vehicle:', this.vehicle);

    if (this.isEditing) {
      this.vehicleService.update(this.vehicle.id!, this.vehicle).subscribe({
        next: () => {
          this.resetForm();
          this.loadVehicles();
        },
      });
    } else {
      this.vehicleService.create(this.vehicle).subscribe({
        next: () => {
          this.resetForm();
          this.loadVehicles();
        },
      });
    }
  }

  editVehicle(v: Vehicle): void {
    this.vehicle = { ...v };
    this.isEditing = true;
  }

viewVehicle(v: Vehicle): void {
  this.viewData = v;
}
  viewData: Vehicle | null = null;




  deleteVehicle(id: number): void {
    if (confirm('Are you sure you want to delete this vehicle?')) {
      this.vehicleService.delete(id).subscribe(() => this.loadVehicles());
    }
  }

  resetForm(): void {
    this.vehicle = this.getEmptyVehicle();
    this.isEditing = false;
  }
}

