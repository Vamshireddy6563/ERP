export interface Year {
  year_id?: number;          // Primary key from backend
  year_type: number;         // 0 = Academic, 1 = Financial
  year_name: string;         // e.g. "2025-2026"
  year_start: string;        // "YYYY-MM-DD"
  year_end: string;          // "YYYY-MM-DD"
  student_year: string;      // e.g. "25-26"
  current_year: number;      // 1 = current/active, 0 = inactive
  year_code: string;         // e.g. "25" or "FY25"
}
