import { ComponentFixture, TestBed } from '@angular/core/testing';

import { Musicals } from './musicals';

describe('Musicals', () => {
  let component: Musicals;
  let fixture: ComponentFixture<Musicals>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Musicals],
    }).compileComponents();

    fixture = TestBed.createComponent(Musicals);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
