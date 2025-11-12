import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, NgForm } from '@angular/forms';
import { UserRoleService } from '../../services/userrole.service';

export interface UserRole {
  id?: number;
  permission_type: string;
}

@Component({
  selector: 'app-userroles',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './userroles.html',
  styleUrls: ['./userroles.css']
})
export class UserRolesComponent implements OnInit {
  role: UserRole = { permission_type: '' };
  roles: UserRole[] = [];
  selectedRole: UserRole | null = null;
  editRole: UserRole | null = null;

  permissionTypes = ['Management', 'Principal', 'Cashier', 'Operator', 'Staff'];

  filter = {
    permission_type: '',
    search: ''
  };

  constructor(private roleService: UserRoleService) {}

  ngOnInit(): void {
    this.loadRoles();
  }

  loadRoles(): void {
    this.roleService.getRoles().subscribe({
      next: (res) => (this.roles = res || []),
      error: (err) => console.error('Error fetching roles:', err),
    });
  }

  addUserRole(form: NgForm): void {
    if (!this.role.permission_type) return;

    this.roleService.addRole(this.role).subscribe({
      next: () => {
        this.loadRoles();
        this.resetForm();
        alert('Role added successfully!');
        form.resetForm();
      },
      error: (err) => console.error('Error adding role:', err),
    });
  }

  viewUserRole(r: UserRole): void {
    this.selectedRole = r;
  }

  editUserRole(r: UserRole): void {
    this.editRole = { ...r };
  }

  updateUserRole(): void {
    if (!this.editRole || !this.editRole.id) return;

    if (confirm('Are you sure you want to update this role?')) {
      this.roleService.updateRole(this.editRole.id, this.editRole).subscribe({
        next: () => {
          this.loadRoles();
          this.cancelEdit();
          alert('Role updated successfully!');
        },
        error: (err) => console.error('Error updating role:', err),
      });
    }
  }

  cancelEdit(): void {
    this.editRole = null;
  }

  deleteUserRole(r: UserRole): void {
    if (!r.id) return;

    if (confirm('Are you sure you want to delete this role?')) {
      this.roleService.deleteRole(r.id).subscribe({
        next: () => {
          this.loadRoles();
          alert('Role deleted successfully!');
        },
        error: (err) => console.error('Error deleting role:', err),
      });
    }
  }

  filteredRoles(): UserRole[] {
    return this.roles.filter((r) => {
      if (this.filter.permission_type && r.permission_type !== this.filter.permission_type) return false;
      if (this.filter.search && !r.permission_type.toLowerCase().includes(this.filter.search.toLowerCase())) return false;
      return true;
    });
  }

  resetFilters(): void {
    this.filter = {
      permission_type: '',
      search: ''
    };
  }

  resetForm(): void {
    this.role = { permission_type: '' };
  }
}
