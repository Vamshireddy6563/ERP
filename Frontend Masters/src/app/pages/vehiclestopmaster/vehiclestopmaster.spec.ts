import { ComponentFixture, TestBed } from '@angular/core/testing';

import { Vehiclestopmaster } from './vehiclestopmaster';

describe('Vehiclestopmaster', () => {
  let component: Vehiclestopmaster;
  let fixture: ComponentFixture<Vehiclestopmaster>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Vehiclestopmaster]
    })
    .compileComponents();

    fixture = TestBed.createComponent(Vehiclestopmaster);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
