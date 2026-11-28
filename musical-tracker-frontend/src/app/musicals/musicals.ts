import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

import { Musical } from '../models/musical';
import { MusicalService } from '../services/musical.service';

@Component({
  selector: 'app-musicals',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './musicals.html',
  styleUrls: ['./musicals.css']
})
export class MusicalsComponent implements OnInit {

  musicals: Musical[] = [];

  newMusical = '';

  constructor(
    private musicalService: MusicalService
  ) {}

  ngOnInit(): void {
    this.loadMusicals();
  }

  loadMusicals(): void {
    this.musicalService.getMusicals().subscribe(
      data => {
        this.musicals = data;
      }
    );
  }

  addMusical(): void {

    const title = this.newMusical.trim();

    if (!title) {
      return;
    }

    this.musicalService
      .addMusical(title)
      .subscribe(() => {

        this.newMusical = '';
        this.loadMusicals();

      });
  }

  markAsSeen(id: number): void {

    this.musicalService
      .markAsSeen(id)
      .subscribe(() => {

        this.loadMusicals();

      });
  }

  removeMusical(id: number): void {

    this.musicalService
      .deleteMusical(id)
      .subscribe(() => {

        this.loadMusicals();

      });
  }
}