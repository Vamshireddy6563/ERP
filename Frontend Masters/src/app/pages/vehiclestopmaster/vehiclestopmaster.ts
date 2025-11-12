import { Component, OnInit } from '@angular/core';
import { VehicleStopService } from '../../services/vehiclestopmaster.service';
import { VehicleStop } from '../../model/vehiclestop.model';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-vehiclestopmaster',
  imports: [FormsModule,CommonModule],
  templateUrl: './vehiclestopmaster.html',
  styleUrl: './vehiclestopmaster.css'
})

export class Vehiclestopmaster implements OnInit {
vehicleStops: VehicleStop[] = [];
 routes:any[]=[];
 years:any[]=[];
  vehicleStop: VehicleStop = { route_id: 0, from_stop: '', to_stop: '', fee: 0, year_id: 0 };
  editingId: number | null = null;
  viewModalData: VehicleStop | null = null;
  selectedRoutes:any[]=[];

  constructor(private vehicleStopService: VehicleStopService) { }

  ngOnInit(): void {
    this.loadVehicleStops();
    this.loadRoutes();
    this.loadYears();
  }

  loadRoutes(): void {
  this.vehicleStopService.getroutes().subscribe({
    next: (res: any[]) => {
      console.log('Routes:', res); 
      this.routes = res;
    },
    error: (err) => console.error('Error loading routes:', err)
  });
}
  
loadYears() {
    this.vehicleStopService.getyears().subscribe(res => {
      this.years = res;
    });
  }



  loadVehicleStops(): void {
    this.vehicleStopService.getAll().subscribe({
      next: data => this.vehicleStops = data,
      error: err => console.error(err)
    });
  }

  onSubmit(): void {
    if (this.editingId) {
      this.vehicleStopService.update(this.editingId, this.vehicleStop).subscribe({
        next: () => { this.loadVehicleStops(); this.onReset(); },
        error: err => console.error(err)
      });
    } else {
      this.vehicleStopService.create(this.vehicleStop).subscribe({
        next: () => { this.loadVehicleStops(); this.onReset(); },
        error: err => console.error(err)
      });
    }
  }

  editVehicleStop(vs: VehicleStop): void {
    this.editingId = vs.id!;
    this.vehicleStop = { ...vs };
  }

  deleteVehicleStop(id: number): void {
    if(confirm('Are you sure you want to delete?')) {
      this.vehicleStopService.delete(id).subscribe({
        next: () => this.loadVehicleStops(),
        error: err => console.error(err)
      });
    }
  }

  viewVehicleStop(vs: VehicleStop): void {
    this.viewModalData = vs;
  }

  onReset(): void {
    this.vehicleStop = { route_id: 0, from_stop: '', to_stop: '', fee: 0, year_id: 0 };
    this.editingId = null;
  }

  closeModal(): void {
    this.viewModalData = null;
  }
}
