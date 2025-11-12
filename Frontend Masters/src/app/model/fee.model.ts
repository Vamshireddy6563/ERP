export interface Fee {
  fee_master_id?: number;
  fee_main_master_id: number;
  fee_name: string;
  fee_shortcode: string;
  concession: number;
  fine_applied: number;
  refundable: number;
  is_material: number;
  feesociety_id: number | null;   // ✅ FIXED HERE
  feegst: number;
  feegstcat: string;
}
