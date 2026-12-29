# Template Angular base

Angular (standalone + signals) com SSR/prerender, Tailwind CSS v4 e ESLint.
Usado por `/novo-cliente`, que copia esta pasta para `clientes/<slug>/site` e troca `__SLUG__`/`angular-base` pelo slug.

Comandos: `npm start`, `npm run build`, `npm run lint`, `npm test`.
Estrutura: `core/` (serviços globais), `shared/ui/` (componentes reutilizáveis), `features/` (páginas), `layout/` (header/footer).
