import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Musical } from '../models/musical';

@Injectable({
  providedIn: 'root'
})
export class MusicalService {

  private apiUrl = 'https://musicalstracker-backend.orangebush-ec60d2f0.italynorth.azurecontainerapps.io';

  constructor(private http: HttpClient) {}

  getMusicals(): Observable<Musical[]> {
    return this.http.get<Musical[]>(
      `${this.apiUrl}/musicals`
    );
  }

  addMusical(title: string) {
    return this.http.post(
      `${this.apiUrl}/musicals`,
      { title }
    );
  }

  markAsSeen(id: number) {
    return this.http.put(
      `${this.apiUrl}/musicals/${id}/seen`,
      {}
    );
  }

  deleteMusical(id: number) {
    return this.http.delete(
      `${this.apiUrl}/musicals/${id}`
    );
  }
}