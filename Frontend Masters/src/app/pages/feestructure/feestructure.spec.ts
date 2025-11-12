import { ComponentFixture, TestBed } from '@angular/core/testing';

import { Feestructure } from './feestructure';

describe('Feestructure', () => {
  let component: Feestructure;
  let fixture: ComponentFixture<Feestructure>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Feestructure]
    })
    .compileComponents();

    fixture = TestBed.createComponent(Feestructure);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
