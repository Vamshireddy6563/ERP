import { ComponentFixture, TestBed } from '@angular/core/testing';

import { Vehiclemaster } from './vehiclemaster';

describe('Vehiclemaster', () => {
  let component: Vehiclemaster;
  let fixture: ComponentFixture<Vehiclemaster>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Vehiclemaster]
    })
    .compileComponents();

    fixture = TestBed.createComponent(Vehiclemaster);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
