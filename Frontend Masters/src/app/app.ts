import { Component, signal } from '@angular/core';
import { RouterOutlet } from '@angular/router';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterOutlet],   // ✅ Removed Login & Masters
  templateUrl: './app.html',
  styleUrls: ['./app.css']   // ✅ corrected property name: styleUrls (plural)
})
export class App {
  protected readonly title = signal('my-app');
}
