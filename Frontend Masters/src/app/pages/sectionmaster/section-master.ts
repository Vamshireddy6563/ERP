import { Component, OnInit } from '@angular/core';
import { NgForm } from '@angular/forms';
import { SectionService } from '../../services/section.service';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';

@Component({
  selector: 'app-section-master',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './section-master.html',
  styleUrls: ['./section-master.css']
})
export class SectionMaster implements OnInit {
  sections: any[] = [];
  filteredSections: any[] = [];
  searchTerm: string = '';
  editSection: boolean = false;

  institutes: any[] = [];
  campuses: any[] = [];
  filteredCampuses: any[] = [];

  selectedSection: any = null;

  section: any = {
    id: null,
    section_name: '',
    academic_course_id: 0,
    comp_course_id: 0,
    campus_id: '',
    inst_id: '',
  };

  constructor(
    private sectionService: SectionService,
    private http: HttpClient
  ) {}

  ngOnInit(): void {
    this.loadSections();
    this.loadInstitutes();
    this.loadCampuses();
  }

  // Load all sections
  loadSections(): void {
    this.sectionService.getSections().subscribe({
      next: (data) => {
        this.sections = data;
        this.filteredSections = data;
      },
      error: (err) => console.error('Error loading sections:', err),
    });
  }

  // Load all institutes
  loadInstitutes(): void {
    this.http.get<any[]>('http://127.0.0.1:8000/institutes/').subscribe({
      next: (data) => (this.institutes = data),
      error: (err) => console.error('Error loading institutes:', err),
    });
  }

  // Load all campuses
  loadCampuses(): void {
    this.http.get<any[]>('http://127.0.0.1:8000/campus/').subscribe({
      next: (data) => (this.campuses = data),
      error: (err) => console.error('Error loading campuses:', err),
    });
  }

  // Filter campuses by selected institute
  onInstituteChange(): void {
    const selectedInstId = this.section.inst_id;
    this.filteredCampuses = this.campuses.filter(
      (campus) => campus.inst_id === parseInt(selectedInstId)
    );
    this.section.campus_id = '';
  }

  applyFilters(): void {
    const term = this.searchTerm.toLowerCase();
    this.filteredSections = this.sections.filter(
      (s) =>
        s.section_name.toLowerCase().includes(term)
    );
  }

  resetFilters(): void {
    this.searchTerm = '';
    this.filteredSections = this.sections;
  }

  // CREATE
  onSubmit(form: NgForm): void {
    if (form.invalid) return;
    this.sectionService.createSection(this.section).subscribe({
      next: () => {
        this.loadSections();
        this.resetForm();
      },
      error: (err) => console.error('Error saving section:', err),
    });
  }

  // EDIT
  editSectionRecord(sec: any): void {
    this.section = { ...sec };
    this.editSection = true;
    this.onInstituteChange();
  }

  // UPDATE
  updateSection(): void {
    this.sectionService.updateSection(this.section.id, this.section).subscribe({
      next: () => {
        this.loadSections();
        this.cancelEdit();
      },
      error: (err) => console.error('Error updating section:', err),
    });
  }

  // CANCEL
  cancelEdit(): void {
    this.resetForm();
    this.editSection = false;
  }

  // VIEW
  viewSection(sec: any): void {
    this.selectedSection = { ...sec };
  }

  // DELETE
  deleteSection(id: number): void {
    if (confirm('Are you sure you want to delete this section?')) {
      this.sectionService.deleteSection(id).subscribe({
        next: () => this.loadSections(),
        error: (err) => console.error('Error deleting section:', err),
      });
    }
  }

  // Helpers
  getInstituteName(id: number): string {
    const inst = this.institutes.find(i => i.id === id);
    return inst ? inst.institute_name : `ID: ${id}`;
  }

  getCampusName(id: number): string {
    const campus = this.campuses.find(c => c.campus_id === id);
    return campus ? campus.campus_name : `ID: ${id}`;
  }

  resetForm(): void {
    this.section = {
      id: null,
      section_name: '',
      academic_course_id: 0,
      comp_course_id: 0,
      campus_id: '',
      inst_id: '',
    };
    this.filteredCampuses = [];
    this.editSection = false;
  }
}
