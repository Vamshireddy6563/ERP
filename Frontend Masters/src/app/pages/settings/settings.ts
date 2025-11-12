
// src/app/pages/settings/settings.ts
import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-settings',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './settings.html',
  styleUrls: ['./settings.css']
})
export class Settings {
  settings = {
    companyName: 'My Company',
    timeZone: 'Asia/Kolkata',
    maxAnnualLeave: 24,
    carryForward: true,
    holidays: ['2025-01-01', '2025-08-15'],
    emailNotifications: true,
    smsNotifications: false,
    apiKey: '',
    enable2FA: false,
    passwordPolicy: 'medium'
  };

  newHoliday: string = '';

  /** Save settings (stub) */
  saveSettings() {
    console.log('Settings saved:', this.settings);
    alert('✅ Settings saved successfully!');
  }

  /** Add holiday */
  addHoliday() {
    if (this.newHoliday) {
      this.settings.holidays.push(this.newHoliday);
      this.newHoliday = '';
    }
  }

  /** Remove holiday */
  removeHoliday(index: number) {
    this.settings.holidays.splice(index, 1);
  }
}
