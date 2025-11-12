
// src/app/pages/leave/leave.component.ts
import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { LeaveService } from '../../services/leave.service';
import { LeaveModel } from '../../model/leave.model';

@Component({
  selector: 'app-leave',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './leave.html',
  styleUrls: ['./leave.css']
})
export class Leave implements OnInit {
  leaveList: LeaveModel[] = [];
  newLeave: LeaveModel = this.getEmptyLeave();
  selectedLeave: LeaveModel | null = null;

  

  constructor(private leaveService: LeaveService) {}

  ngOnInit(): void {
    this.loadLeaves();
  }

  /** Load all leaves from API */
  loadLeaves() {
    this.leaveService.getAllLeaves().subscribe({
      next: (res: any) => {
        this.leaveList = res.data || res || [];
      },
      error: (err: any) => {
        console.error('❌ Error loading leaves:', err);
        alert('Failed to load leave requests');
      }
    });
  }

  /** Add leave request */
  addLeave() {
    if (this.newLeave.fromDate && this.newLeave.toDate) {
      const from = new Date(this.newLeave.fromDate);
      const to = new Date(this.newLeave.toDate);
      this.newLeave.days = Math.floor(
        (to.getTime() - from.getTime()) / (1000 * 60 * 60 * 24)
      ) + 1;
    }

    this.leaveService.onAddLeave(this.newLeave).subscribe({
      next: () => {
        alert('✅ Leave request added successfully');
        this.loadLeaves();
        this.newLeave = this.getEmptyLeave();
      },
      error: (err: any) => {
        console.error('❌ Error adding leave:', err);
        alert('Failed to add leave request');
      }
    });
  }

  /** Select a leave for viewing */
  viewLeave(leave: LeaveModel) {
    this.selectedLeave = leave;
  }

  /** Approve leave */
  approveLeave(leave: LeaveModel) {
    this.leaveService.approveLeave(leave.leaveId).subscribe({
      next: () => {
        alert('✅ Leave approved');
        this.loadLeaves();
      },
      error: (err: any) => {
        console.error('❌ Error approving leave:', err);
        alert('Failed to approve leave');
      }
    });
  }

  /** Reject leave */
  rejectLeave(leave: LeaveModel) {
    this.leaveService.rejectLeave(leave.leaveId).subscribe({
      next: () => {
        alert('❌ Leave rejected');
        this.loadLeaves();
      },
      error: (err: any) => {
        console.error('❌ Error rejecting leave:', err);
        alert('Failed to reject leave');
      }
    });
  }

  /** Delete leave */
  deleteLeave(id: number) {
    this.leaveService.deleteLeave(id).subscribe({
      next: () => {
        alert('🗑️ Leave deleted');
        this.loadLeaves();
      },
      error: (err: any) => {
        console.error('❌ Error deleting leave:', err);
        alert('Failed to delete leave');
      }
    });
  }

  /** Computed helpers for template */
  get hasPending(): boolean {
    return this.leaveList && this.leaveList.some(l => l.status === 'Pending');
  }

  get hasApproved(): boolean {
    return this.leaveList && this.leaveList.some(l => l.status === 'Approved');
  }

  /** Utility: empty leave template */
  private getEmptyLeave(): LeaveModel {
    return {
      leaveId: 0,
      employeeId: 0,
      employee: '',
      leaveType: '',
      fromDate: '',
      toDate: '',
      days: 0,
      reason: '',
      status: 'Pending',
      approvedDate: null
    };
  }
}
