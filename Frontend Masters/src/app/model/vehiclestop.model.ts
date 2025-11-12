export interface VehicleStop {
  id?: number;
  route_id: number;
  from_stop: string;
  to_stop: string;
  fee: number;
  year_id: number;
}
