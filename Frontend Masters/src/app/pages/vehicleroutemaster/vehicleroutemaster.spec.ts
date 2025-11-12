import { ComponentFixture, TestBed } from '@angular/core/testing';

import { Vehicleroutemaster } from './vehicleroutemaster';

describe('Vehicleroutemaster', () => {
  let component: Vehicleroutemaster;
  let fixture: ComponentFixture<Vehicleroutemaster>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Vehicleroutemaster]
    })
    .compileComponents();

    fixture = TestBed.createComponent(Vehicleroutemaster);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
