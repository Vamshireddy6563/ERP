export interface Room {
  room_id?: number;
  room_name: string;
  room_no: string;
  floor_id: number | null;
  hostel_id: number | null;
  campus_id: number | null;
  student_code?: string | null;
  student_info?: string | null;
}
