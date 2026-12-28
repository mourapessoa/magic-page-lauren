# Working with Magic Page Lauren

Start in the relevant application directory. The examples use Codex syntax. For Claude Code, Cursor, Devin or a file-reading agent, [use the corresponding entry point](INSTALLATION.md) and keep the rest of the request. Mention the page, task, data that must survive and any non-negotiable constraint. Use an explicit mention to choose the skill. The command is part of the prompt. There is no separate Lauren CLI.

## Whole-screen review

Use `MAGIC` to review visible copy, hierarchy, grouping, narrow layouts, duplicate actions and interaction states together. A request for suggestions stays in chat. Add a target and the desired outcome. For example, ask to preserve invoice identifiers and verify that the date range shown on screen matches the export.

Use `FILTERS` when the result set has scattered controls. Request one grouped entry, an applied summary, a clear reset policy and a check that cancellation keeps the current results. A request to change the interface starts discovery.

## Read-only work

Use `$magic-page-lauren critique landing page` to review a rendered page or supplied screenshot. Ask for `$magic-page-lauren audit interface` for a coverage report. Use `$magic-page-lauren suggest next steps for the billing area` for ranked options. A choice leads to discovery before any modification. Pure analysis returns in chat.

## Exemplo de intervenção em português

**Usuário** — `$magic-page-lauren responsive tabela de clientes`

**Lauren** — A tela usa a grade compartilhada do CRM. A largura mínima de 780 px pode afastar as ações em telas pequenas.

1. O objetivo principal é localizar um cliente ou comparar saldos?
2. Mantemos o azul e a tipografia da grade atual ou seguimos o tema dos relatórios?
3. Você prefere priorizar o toque, o desktop, experiências distintas ou só corrigir a quebra atual?
4. O ajuste deve ser leve, moderado, profundo ou um redesign completo?
5. Quais colunas, ações, componentes ou integrações devo preservar?

**Usuário** — Quero comparar saldos. Mantenha o azul e as quatro colunas. Não altere a API nem crie documentos.

**Lauren** — Plano de implementação da Magic Page Lauren. Proponho **OPERATE** com **TABLE** e **RESPONSIVE**. Assumo intensidade moderada e prioridade para comparação no celular.

1. A tabela usa uma largura mínima fixa dentro do painel.
2. A regra pode levar a rolagem para a página inteira e afastar o saldo.
3. A prioridade é manter identificador, cliente, saldo e ação juntos.
4. No celular, a tabela terá uma região de rolagem identificada e indicação de continuidade.
5. No tablet e no desktop, os valores ocuparão colunas alinhadas com ações compactas.
6. Ajustarei o contêiner, os limites de largura e o foco em CSS. O JavaScript será preservado.
7. A mudança ficará em `CustomersTable` e no módulo de estilos da página.
8. A única adição será o contêiner da tabela. Sem exclusões, documentos ou novas bibliotecas.
9. Preservarei filtros, API e seleção. Vou conferir menus junto às bordas.
10. Compararei as capturas antes e depois nas [sete resoluções](../.agents/skills/magic-page-lauren/references/visual-regression.md). Verificarei rolagem local, acesso à última linha, teclado, toque e testes existentes. Se o navegador falhar, indicarei as lacunas.

Este é o plano de implementação da Magic Page Lauren. Deseja aprovar este modo de execução?

- Aprovar e executar.
- Ajustar o plano.
- Cancelar.

**Usuário** — Aprovar e executar.

A entrega deve indicar os arquivos alterados, o resultado em cada experiência e o que foi efetivamente verificado. Se o plano precisar de ajustes, a versão revisada também depende de aprovação. Cancelar encerra a intervenção.

## Product memory

Use `$magic-page-lauren init capture the product roles` or `$magic-page-lauren document the current theme`. Product context belongs in PRODUCT.md and design decisions in DESIGN.md at the agreed app root. Existing guidance takes priority. Missing documents are optional plan items. Each proposed update must be approved.

## What a result should prove

For each important task look for baseline evidence, intended behavior, changed component, final evidence and a verdict. Page width alone cannot prove that a menu works. A real interaction check can establish whether a keyboard user reached it. When only an image is available, expect visual findings and explicit unknowns.
