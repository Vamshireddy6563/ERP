export interface FeeStructure {
  id?: number;
  fee_main_master_id: number;
  fee_master_id: number;
  course_id: number;
  campus_id: number;
  adm_cat_id: number;
  currency_id: number;
  academic_year_id: number;
  terms: string;
  amount: number;
  max_conc: number;
  inst_id: number;
  fsociety_id: number;
  feetax: number;
}