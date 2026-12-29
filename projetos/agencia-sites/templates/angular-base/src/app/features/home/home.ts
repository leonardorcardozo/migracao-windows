import { ChangeDetectionStrategy, Component } from '@angular/core';

@Component({
  selector: 'app-home',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <section class="mx-auto max-w-5xl px-4 py-24 text-center">
      <h1 class="font-display text-4xl font-bold">Template base da agência</h1>
      <p class="mt-4 text-lg">Substitua esta página pela implementação do cliente.</p>
    </section>
  `,
})
export class Home {}
