
import { Component, OnInit, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { EmployeeService } from '../../services/employee';

interface LeaveModel {
  leaveId: number;
  employee: string;
  leaveType: string;
  fromDate: string;
  toDate: string;
  days: number;
  reason: string;
  status: string;
  approvedDate?: string;
}

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './dashboard.html',
  styleUrls: ['./dashboard.css']
})
export class Dashboard implements OnInit {
  private employeeService = inject(EmployeeService);

  // Dashboard stats
  totalEmployees = 0;
  activeLeaves = 0;
  pendingApprovals = 0;
  thisMonth = 0;

  // Employee form
  newEmployee: any = {
    employeeName: '',
    contactNo: '',
    emailId: '',
    deptName: '',
    role: ''
  };

  // Leave management
  leaveList: LeaveModel[] = [];
  newLeave: LeaveModel = {
    leaveId: 0,
    employee: '',
    leaveType: '',
    fromDate: '',
    toDate: '',
    days: 0,
    reason: '',
    status: 'Pending'
  };

  ngOnInit(): void {
    this.loadDashboardStats();
  }

  /** 🔹 Load Dashboard Stats (dummy / from API if available) */
  loadDashboardStats() {
    this.employeeService.getAllEmployee().subscribe({
      next: (res: any) => {
        this.totalEmployees = res.data?.length || 0;
      },
      error: (err: any) => {
        console.error('Error loading employees:', err);
      }
    });

    // Update stats from leave list
    this.activeLeaves = this.leaveList.filter(l => l.status === 'Approved').length;
    this.pendingApprovals = this.leaveList.filter(l => l.status === 'Pending').length;
    this.thisMonth = this.leaveList.length; // quick example: count all requests
  }

  /** 🔹 Add new employee */
  addEmployee() {
    if (!this.newEmployee.employeeName || !this.newEmployee.emailId) {
      alert('Please fill in all required fields');
      return;
    }

    this.employeeService.addEmployee(this.newEmployee).subscribe({
      next: () => {
        alert('✅ Employee added successfully');
        this.newEmployee = {
          employeeName: '',
          contactNo: '',
          emailId: '',
          deptName: '',
          role: ''
        };
        this.loadDashboardStats();
      },
      error: (err: any) => {
        console.error('❌ Error adding employee:', err);
        alert('Failed to add employee');
      }
    });
  }

  /** 🔹 Add new leave request */
  addLeave() {
    if (!this.newLeave.employee || !this.newLeave.leaveType || !this.newLeave.fromDate || !this.newLeave.toDate) {
      alert('⚠️ Please fill in all required fields');
      return;
    }

    const newEntry: LeaveModel = {
      ...this.newLeave,
      leaveId: Date.now(),
      status: 'Pending'
    };

    this.leaveList.push(newEntry);

    alert('✅ Leave request submitted');
    this.newLeave = {
      leaveId: 0,
      employee: '',
      leaveType: '',
      fromDate: '',
      toDate: '',
      days: 0,
      reason: '',
      status: 'Pending'
    };

    this.loadDashboardStats();
  }

  /** 🔹 Approve leave */
  approveLeave(leave: LeaveModel) {
    leave.status = 'Approved';
    leave.approvedDate = new Date().toISOString().split('T')[0];
    this.loadDashboardStats();
  }

  /** 🔹 Reject leave */
  rejectLeave(leave: LeaveModel) {
    leave.status = 'Rejected';
    this.loadDashboardStats();
  }
  
}