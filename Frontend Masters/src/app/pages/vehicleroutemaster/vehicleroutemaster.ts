import { Component } from '@angular/core';
import { VehicleRoute } from '../../model/vehicleroutemaster.model';
import { VehicleRouteService } from '../../services/vehicleroutemaster.service';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-vehicleroutemaster',
  imports: [FormsModule,CommonModule],
  templateUrl: './vehicleroutemaster.html',
  styleUrl: './vehicleroutemaster.css'
})
export class Vehicleroutemaster {

  routes: VehicleRoute[] = [];
  route: VehicleRoute = this.emptyRoute();
  editingId: number | null = null;
   selectedRoute: VehicleRoute | null = null;

  // Replace with real campus data if available
  campuses: any[] = [];
  filteredCampuses: any[] = [];

  selectedCampuses: number[] = [];

  constructor(private routeService: VehicleRouteService) {}

  ngOnInit(): void {
    this.loadRoutes();
    this.loadCampuses();
  }

  emptyRoute(): VehicleRoute {
    return {
      campus_id:'',
      route_name: '',
      route_short_code: ''
    };
  }

  loadCampuses() {
    this.routeService.getCampuses().subscribe(res => {
      this.campuses = res;
    });
  }

   onCampusSelectionChange(event: any) {
    const campusId = +event.target.value;
    if (event.target.checked) {
      this.selectedCampuses.push(campusId);
    } else {
      this.selectedCampuses = this.selectedCampuses.filter(id => id !== campusId);
    }
  }

  loadRoutes(): void {
    this.routeService.getAll().subscribe({
      next: data => this.routes = data,
      error: err => console.error('Failed to load routes', err)
    });
  }

   onSubmit(): void {

      if (this.editingId) {
        this.routeService.update(this.editingId, this.route).subscribe({
          next: () => {
            this.loadRoutes();
            this.onReset();
            alert('Route updated successfully!');
          },
          error: err => console.error('Update failed', err)
        });
      } else {
        this.routeService.create(this.route).subscribe({
          next: () => {
            this.loadRoutes();
            this.onReset();
          },
          error: err => console.error('Create failed', err)
        });
      }
    }
  
    onEdit(route: VehicleRoute): void {
      this.route = { ...route };
      this.editingId = route.id ?? null;
    }
  onView(route:VehicleRoute): void {
    this.selectedRoute = route;
    
  }
  onDelete(id?: number): void {
    if (!id) return;
    if (!confirm('Are you sure you want to delete this route?')) return;

    this.routeService.delete(id).subscribe({
      next: () => this.loadRoutes(),

      error: err => console.error('Delete failed', err)
    });
  }

  onReset(): void {
    this.route = this.emptyRoute();
    this.editingId = null;
  }

}
