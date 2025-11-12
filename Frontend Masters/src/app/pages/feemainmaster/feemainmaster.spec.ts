import { ComponentFixture, TestBed } from '@angular/core/testing';

import { Feemainmaster } from './feemainmaster';

describe('Feemainmaster', () => {
  let component: Feemainmaster;
  let fixture: ComponentFixture<Feemainmaster>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Feemainmaster]
    })
    .compileComponents();

    fixture = TestBed.createComponent(Feemainmaster);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
