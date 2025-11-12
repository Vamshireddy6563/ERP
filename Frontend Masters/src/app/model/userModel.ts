 
 
//  export interface userModel 
//  {
//     user_name: string,
//     user_email: string,
//     user_mobile: string,
//     permission_id: number,
//     alloted_campus_ids: [],
//     alloted_inst_ids: [],
//     campus_id: Number,
//     inst_id: number,
//     user_status: string
//   };


export class userModel {
  user_name: string = '';
  user_email: string = '';
  user_mobile: string = '';
  permission_id: number = 0;
  alloted_campus_ids: any[] = [];
  alloted_inst_ids: any[] = [];
  campus_id: number = 0;
  inst_id: number = 0;
  user_status: string = '';
}


// {
//   "user_name": "Ravi Kumar",
//   "user_email": "ravi.kumar@nps.edu.in",
//   "user_mobile": "+91-9876543119",
//   "permission_id": 2,
//   "alloted_campus_ids": [
//     1,
//     6
//   ],
//   "alloted_inst_ids": [
//     1
//   ],
//   "campus_id": 1,
//   "inst_id": 1,
//   "user_status": "Active",
//   "user_id": 1
// }