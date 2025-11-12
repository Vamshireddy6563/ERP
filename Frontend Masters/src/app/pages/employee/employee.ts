import { Component, ElementRef, OnInit,inject, viewChild,ViewChild } from '@angular/core';
import { EmployeeService } from '../../services/employee';

import { APIReponseModel, EmployeeList, EmployeeModel } from '../../model/Employee.model';
import { Observable } from 'rxjs';
import { AsyncPipe } from '@angular/common';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-employee',
  imports: [AsyncPipe,FormsModule],
  templateUrl: './employee.html',
  styleUrl: './employee.css'
})
export class Employee implements OnInit {

  employeeServices = inject(EmployeeService);
  employeeList: EmployeeList[]=[];

  @ViewChild("newModal") newModel!: ElementRef;
  employeeObj:EmployeeModel = new EmployeeModel();

  deptList$:Observable< any[]> = new Observable<any[]>;

  roleList$:Observable< any[]> = new Observable<any[]>;


  ngOnInit(): void {
    this.getEmployees();
    this.deptList$ = this.employeeServices.getDept();
    this.roleList$ = this.employeeServices.getRoles();

    
  }
  getEmployees() {
    this.employeeServices.getAllEmployee().subscribe({
      next:(Response:APIReponseModel) => {
        this.employeeList = Response.data;

      },
      error:()=>{

      }
      
    })

  }

  openModel () {
    if(this.newModel) {
      this.newModel.nativeElement.style.display="block"
    }
  }
  closeModel () {
    if(this.newModel) {
      this.newModel.nativeElement.style.display="none"
    }
  }
  onSaveEmployee() {
    this.employeeServices.onsaveNewEmployee(this.employeeObj).subscribe({
      next:(res:any) =>{
        if(res.result){
          this.getEmployees();

          alert("Employee Created Success")
          this.closeModel()

        }else {
          alert(res.message)
        }
        

      },
      error:()=>{

      }
    })
  }
}

