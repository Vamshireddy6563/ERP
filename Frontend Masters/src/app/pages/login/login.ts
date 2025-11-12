import { Component, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { RouterOutlet } from '@angular/router';
import { UserService } from '../../services/user.service';

@Component({
  selector: 'app-login',
  imports: [FormsModule, RouterOutlet],
  templateUrl: './login.html',
  styleUrls: ['./login.css']
})
export class Login {
  loginObj = {
    user_email: ''
  };

  userServices = inject(UserService);
  router = inject(Router);

  onLogin() {
    const email = this.loginObj.user_email;

    if (!email) {
      alert('Please enter an email');
      return;
    }

    console.log('Email entered:', email); // ✅ Debug check

    this.userServices.onLogin(email).subscribe({
      next: (result: any) => {
        console.log('API result:', result); // ✅ Debug check

        if (result && result.user_status === 'Active') {
          alert('Login Success');
          localStorage.setItem('leaveUser', JSON.stringify(result.data));
          this.router.navigateByUrl('/dashboard');
        } else {
          alert(result?.message || 'Login failed');
        }
      },
      error: (err) => {
        console.error('API Error:', err);
        alert('API Error');
      }
    });
  }
}
