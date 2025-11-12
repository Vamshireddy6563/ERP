export interface LeaveModel {
  leaveId: number;
  employeeId?: number;
  employee: string;
  leaveType: string;
  fromDate: string;
  toDate: string;
  days: number;
  reason: string;
  status: string;
  approvedDate: string | null;
}