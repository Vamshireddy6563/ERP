import { Component, OnInit } from '@angular/core';
import { NgForm } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { UserService } from '../../services/user.service';

@Component({
  selector: 'app-user-master',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './usermaster.html',
  styleUrls: ['./usermaster.css']
})
export class UserMasterComponent implements OnInit {
  userModel: any = {
    user_name: '',
    user_email: '',
    user_mobile: '',
    permission_id: 0,
    alloted_campus_ids: [],
    alloted_inst_ids: [],
    campus_id: 0,
    inst_id: 0,
    user_status: 'Active'
  };

  edit_user_info = false;
  users: any[] = [];
  filteredUsers: any[] = [];
  roles: any[] = [];
  institutes: any[] = [];
  campuses: any[] = [];
  filteredCampuses: any[] = [];

  selectedCampuses: number[] = [];
  primaryCampusId: number | null = null;

  filterStatus = '';
  searchTerm = '';

  constructor(private userService: UserService) {}

  ngOnInit(): void {
    this.loadInstitutes();
    this.loadCampuses();
    this.loadRolesAndUsers();
  }

  loadInstitutes() {
    this.userService.getInstitutes().subscribe(res => (this.institutes = res));
  }

  loadCampuses() {
    this.userService.getCampuses().subscribe(res => {
      this.campuses = res;
      console.log('✅ Loaded campuses:', this.campuses);
    });
  }

  loadRolesAndUsers() {
    this.userService.getUserRoles().subscribe(rolesRes => {
      this.roles = rolesRes;
      this.userService.getUsers().subscribe(usersRes => {
        this.users = usersRes.map(user => {
          const matchedRole = this.roles.find(r => r.id === user.permission_id);
          return {
            ...user,
            role_name: matchedRole
              ? `${matchedRole.permission_type} (ID: ${matchedRole.id})`
              : 'N/A'
          };
        });
        this.filteredUsers = [...this.users];
      });
    });
  }

  onInstituteChange(event: any) {
    const instId = +event.target.value;
    this.filteredCampuses = this.campuses.filter(c => c.inst_id === instId);
    this.selectedCampuses = [];
    this.primaryCampusId = null;
  }

  onCampusSelectionChange(event: any) {
    const campusId = +event.target.value;
    if (event.target.checked) {
      this.selectedCampuses.push(campusId);
    } else {
      this.selectedCampuses = this.selectedCampuses.filter(id => id !== campusId);
      if (this.primaryCampusId === campusId) {
        this.primaryCampusId = null;
      }
    }
  }

  onSubmit(form: NgForm) {
    if (form.invalid) return;

    this.userModel.permission_id = Number(this.userModel.permission_id);
    this.userModel.inst_id = Number(this.userModel.inst_id);
    this.userModel.campus_id = this.primaryCampusId || 0;
    this.userModel.alloted_campus_ids = [...this.selectedCampuses];
    this.userModel.alloted_inst_ids = this.userModel.inst_id
      ? [this.userModel.inst_id]
      : [];

    const payload = { ...this.userModel };
    console.log('Submitting payload:', payload);

    if (this.edit_user_info) {
      this.userService.updateUser(this.userModel.id, payload).subscribe({
        next: () => {
          this.loadRolesAndUsers();
          form.resetForm();
          this.selectedCampuses = [];
          this.primaryCampusId = null;
          this.edit_user_info = false;
        },
        error: err => console.error('Update Error:', err)
      });
    } else {
      this.userService.addUser(payload).subscribe({
        next: () => {
          this.loadRolesAndUsers();
          form.resetForm();
          this.selectedCampuses = [];
          this.primaryCampusId = null;
        },
        error: err => console.error('Add User Error:', err)
      });
    }
  }

  editUser(user: any) {
    this.userModel = { ...user };
    this.edit_user_info = true;
    this.filteredCampuses = this.campuses.filter(c => c.inst_id === this.userModel.inst_id);
    this.selectedCampuses = Array.isArray(user.alloted_campus_ids)
      ? user.alloted_campus_ids
      : [];
    this.primaryCampusId = user.campus_id;
  }

  viewUser(user: any) {
    alert(JSON.stringify(user, null, 2));
  }

  deleteUser(id: number) {
    if (confirm('Are you sure you want to delete this user?')) {
      this.userService.deleteUser(id).subscribe(() => this.loadRolesAndUsers());
    }
  }

  filterUsers() {
    this.filteredUsers = this.users.filter(u => {
      const matchesStatus = this.filterStatus ? u.user_status === this.filterStatus : true;
      const matchesSearch = this.searchTerm
        ? (u.user_name.toLowerCase().includes(this.searchTerm.toLowerCase()) ||
           u.user_email.toLowerCase().includes(this.searchTerm.toLowerCase()))
        : true;
      return matchesStatus && matchesSearch;
    });
  }

  resetFilters() {
    this.filterStatus = '';
    this.searchTerm = '';
    this.filteredUsers = [...this.users];
  }
}
