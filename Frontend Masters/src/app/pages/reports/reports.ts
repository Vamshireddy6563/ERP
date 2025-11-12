import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-reports',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './reports.html',
  styleUrls: ['./reports.css']
})
export class Reports {

  /** 🔹 Export report handler */
  exportReport(type: string, format: string) {
    // TODO: Replace with real backend integration
    console.log(`Exporting ${type} report as ${format.toUpperCase()}`);

    alert(`📂 ${type.toUpperCase()} report exported as ${format.toUpperCase()}!`);
  }
}