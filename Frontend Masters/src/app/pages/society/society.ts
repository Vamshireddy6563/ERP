import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { SocietyService } from '../../services/society.service';

@Component({
  selector: 'app-society',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './society.html',
  styleUrls: ['./society.css']
})
export class Society implements OnInit {

  society = { society_name: '', address: '', soc_short_code: '', gstin: '', societylabel: '' };
  edit_society_info: any = null;
  selectedSociety: any = null;
  societies: any[] = [];
  filteredSocieties: any[] = [];

  dependencies: string[] = [];
  confirmedDeleteId: number | null = null;

  filterByLabel: string = 'All';
  searchTerm: string = '';

  constructor(private societyService: SocietyService) {}

  ngOnInit(): void {
    this.loadSocieties();
  }

  loadSocieties() {
    this.societyService.getSocieties().subscribe({
      next: (res) => {
        this.societies = res;
        this.filteredSocieties = [...this.societies];
      },
      error: (err) => console.error('Error fetching societies:', err)
    });
  }

  get uniqueLabels(): string[] {
    const labels = this.societies.map(s => s.societylabel).filter(label => label && label.trim() !== '');
    return Array.from(new Set(labels));
  }

  addSociety() {
    this.societyService.addSociety(this.society).subscribe({
      next: (res) => {
        this.societies.push(res);
        this.resetForm();
        this.applyFilters();
      },
      error: (err) => console.error('Error adding society:', err)
    });
  }

  resetForm() {
    this.society = { society_name: '', address: '', soc_short_code: '', gstin: '', societylabel: '' };
  }

  viewSociety(s: any) { this.selectedSociety = s; }

  editSociety(s: any) { this.edit_society_info = { ...s }; }

  updateSociety() {
    if (confirm('Are you sure you want to update this society?')) {
      this.societyService.updateSociety(this.edit_society_info.id, this.edit_society_info).subscribe({
        next: () => { this.loadSocieties(); this.cancelEdit(); },
        error: (err) => console.error('Error updating society:', err)
      });
    }
  }

  cancelEdit() { this.edit_society_info = null; }

  // checkDependenciesBeforeDelete(id: number) {
  //   this.confirmedDeleteId = id;
  //   this.societyService.checkSocietyDependencies(id).subscribe({
  //     next: (res) => {
  //       this.dependencies = res.dependencies || [];
  //       const modal = new (window as any).bootstrap.Modal(document.getElementById('dependencyModal'));
  //       modal.show();
  //     },
  //     error: (err) => console.error('Error checking dependencies:', err)
  //   });
  // }

  deleteSociety(id: number) {
    this.societyService.deleteSociety(id).subscribe({
      next: () => {
        this.societies = this.societies.filter(s => s.id !== id);
        this.applyFilters();
      },
      error: (err) => console.error('Error deleting society:', err)
    });
  }

  applyFilters() {
    this.filteredSocieties = this.societies.filter(s => {
      const labelMatch = this.filterByLabel === 'All' || s.societylabel === this.filterByLabel;
      const searchMatch = this.searchTerm === '' || s.society_name.toLowerCase().includes(this.searchTerm.toLowerCase()) || s.soc_short_code.toLowerCase().includes(this.searchTerm.toLowerCase());
      return labelMatch && searchMatch;
    });
  }

  resetFilters() { this.filterByLabel = 'All'; this.searchTerm = ''; this.applyFilters(); }
}
