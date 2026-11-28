import { Component, signal } from '@angular/core';
import { MusicalsComponent } from './musicals/musicals';

@Component({
  selector: 'app-root',
  imports: [MusicalsComponent],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App {
  protected readonly title = signal('cloud-deployments-seminar-assignment-jorge-albarracin');
}
