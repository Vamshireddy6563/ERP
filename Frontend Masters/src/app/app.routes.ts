import { Routes } from '@angular/router';
import { Login } from './pages/login/login';
import { Layout } from './pages/layout/layout';
import { Dashboard } from './pages/dashboard/dashboard';
import { Employee } from './pages/employee/employee';
import { Leave } from './pages/leave/leave';
import { Reports } from './pages/reports/reports';
import { Settings } from './pages/settings/settings';
import { Society } from './pages/society/society';
import { year } from './pages/year/year';
import { CampusComponent } from './pages/campus/campus.component';
import { HostelComponent } from './pages/hostel/hostel';
import { InstituteComponent } from './pages/institute/institute';
import { UserRolesComponent } from './pages/userroles/userroles';
import { UserMasterComponent } from './pages/usermaster/usermaster';
import { FeeComponent } from './pages/fee/fee';
import { Feestructure } from './pages/feestructure/feestructure';
import { FeemainmasterComponent } from './pages/feemainmaster/feemainmaster';
import { SectionMaster } from './pages/sectionmaster/section-master';
import { CourseMainMaster } from './pages/coursemainmaster/course-main-master';
import { CourseMaster } from './pages/coursemaster/course-master';  
import { VehicleMaster } from './pages/vehiclemaster/vehiclemaster';
import { Vehicleroutemaster } from './pages/vehicleroutemaster/vehicleroutemaster';
import { Vehiclestopmaster } from './pages/vehiclestopmaster/vehiclestopmaster';
import { RoomMasterComponent } from './pages/room-master.component/room-master.component';
import { FloorMaster } from './pages/floormaster/floormaster';
import { StudentAdmissionComponent } from './pages/student_admission/student_admission';
import { Studentinfo } from './pages/studentinfo/studentinfo';
import { StudentFeeMasterComponent } from './pages/student-fee/student-fee-master.component';


export const routes: Routes = [
    { path:'', redirectTo: 'login', pathMatch:'full' },
    { path:'login', component: Login },
    { 
        path:'', component: Layout,
        children:[
            { path:'dashboard', component: Dashboard },
            { path:'employee', component: Employee },
            { path:'leave', component: Leave },
            { path:'reports', component: Reports },
            { path:'settings', component: Settings },
            { path:'society', component: Society },
            { path:'year', component: year },
            { path:'campus', component: CampusComponent },
            { path:'hostel', component: HostelComponent },
            { path:'institute', component: InstituteComponent },
            { path:'userroles', component: UserRolesComponent },
            { path:'user', component: UserMasterComponent },
            { path:'fee', component: FeeComponent },
            { path:'feestructure', component: Feestructure },
            { path : 'feemain', component : FeemainmasterComponent},
            { path : 'section', component : SectionMaster},
            {path:'floormaster',component: FloorMaster},
            { path: 'coursemain', component: CourseMainMaster },
            { path: 'course', component: CourseMaster } ,
            { path:'feestructure',component:Feestructure},
            { path:'vehiclemaster',component:VehicleMaster},
            {path:'route',component:Vehicleroutemaster},
            {path:'stop',component:Vehiclestopmaster},
            {path:'room-master.component',component:RoomMasterComponent}, 
            {path:'student-admission',component:StudentAdmissionComponent},
            {path:'studentinfo',component:Studentinfo},
            {path:'student-fee', component:StudentFeeMasterComponent}
        ]
    }
];
