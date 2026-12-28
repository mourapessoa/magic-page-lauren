# ![Magic Page Lauren](docs/assets/magic-page-lauren.png)

<p align="center">
  <samp>Intelligent UX/UI Engineering</samp><br>
  <a href="#01-instalar">Instalar</a> ·
  <a href="#02-mapa-da-interface">Mapa da interface</a> ·
  <a href="#03-fluxo-de-trabalho">Fluxo</a> ·
  <a href="#04-comandos">Comandos</a> ·
  <a href="#05-antes-e-depois">Antes e depois</a>
</p>

**Magic Page Lauren** é uma skill de UX/UI para **Codex, Claude Code, Cursor, Devin** e outros agentes que leem arquivos. Ela encontra detalhes que atrapalham o uso da tela, como o saldo que sumiu no celular, o filtro distante da lista e a frase pronta que ocupa o lugar de uma instrução útil.

A Lauren sugere o que mudar, implementa o plano aprovado e verifica o resultado em telas de tamanhos diferentes.

Comece com **MAGIC**. O pedido abaixo funciona no chat de um agente com acesso a este repositório.

```text
Leia o SKILL.md em
.agents/skills/magic-page-lauren/
e siga os guias indicados.

MAGIC
Examine evals/fixtures/phone.png.
O que atrapalha a consulta?
Só sugira ajustes. Não edite.
```

Para usar no seu projeto, substitua o caminho da [captura de exemplo](evals/fixtures/phone.png) pela página ou pelo componente a revisar. A Lauren apresenta as prioridades com evidência, impacto e uma forma de verificar cada sugestão.

<details>
<summary><strong>English quick start</strong></summary>

Copy the complete [skill directory](.agents/skills/magic-page-lauren) into `.agents/skills/` in an authorized repository, or `.claude/skills/` for Claude Code. Select the skill in your agent and ask for `MAGIC review the checkout and suggest improvements without editing files`. A file-reading agent can also read SKILL.md and follow its linked guides directly.

For UI changes, Lauren inspects the project, asks five questions and waits for approval of the implementation plan. After approval, it changes the scoped files and reports what it could verify on mobile and desktop.

[Agent setup](docs/INSTALLATION.md) · [Usage](docs/USAGE.md) · [All 30 commands](docs/MODES.md) · [Architecture](docs/ARCHITECTURE.md) · [Test results](evals/RESULTS.md)

</details>

## `01` Instalar

No terminal, baixe a skill uma vez.

```sh
git clone https://github.com/mourapessoa/magic-page-lauren.git
cd magic-page-lauren
```

Com Python 3.10 ou superior, escolha **um** dos comandos abaixo para Bash ou Zsh. Substitua `/caminho/do/projeto` pela raiz do repositório Git que receberá a skill.

**Codex, Cursor e Devin** compartilham a mesma pasta.

```sh
python3 scripts/install.py \
  "/caminho/do/projeto"
```

**Claude Code** usa uma pasta própria.

```sh
python3 scripts/install.py \
  "/caminho/do/projeto" \
  --agent claude
```

O instalador preserva versões existentes. Para instalar manualmente, copie a [pasta magic-page-lauren](.agents/skills/magic-page-lauren) inteira para `.agents/skills/` ou, no Claude Code, para `.claude/skills/`. O uso das instruções dispensa Python.

### Abrir no chat

| Agente | Como chamar |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | Digite `$` e escolha **Magic Page Lauren**. |
| [Claude Code](https://code.claude.com/docs/en/skills) | Use `/magic-page-lauren`. |
| [Cursor](https://cursor.com/docs/context/skills) | Digite `/` no chat do Agent e procure `magic-page-lauren`. |
| [Devin](https://docs.devin.ai/product-guides/skills) | Use `@skills:magic-page-lauren` no repositório conectado. |
| [Devin CLI](https://docs.devin.ai/cli/extensibility/skills/overview) | Use `/magic-page-lauren`. |

Em seguida, escreva o comando e a tarefa na mesma mensagem. Se o agente não listar a skill, indique o caminho de `SKILL.md` no pedido inicial. Em sessões remotas, os arquivos precisam estar na versão do projeto que o agente consegue ler. [Ver instalação e compatibilidade](docs/INSTALLATION.md).

## `02` Mapa da interface

Ao conferir uma fatura, a pessoa precisa identificar o cliente, comparar o saldo e saber se a ação funcionou. O **MAGIC** revisa o percurso inteiro. Cada comando abaixo aprofunda uma parte da análise.

<picture>
  <source media="(max-width: 640px)" srcset="docs/assets/mapa-mobile.svg">
  <img src="docs/assets/mapa-da-interface.svg" alt="Na consulta de faturas, TYPESET organiza o título, FILTERS agrupa período e status, TABLE alinha saldos, HARDEN evita envios duplicados e VISUAL QA verifica a confirmação.">
</picture>

### Como organizar os filtros

**Antes**, os botões de data ficam no cabeçalho, o responsável aparece abaixo do resumo e o status fica depois da tabela. A pessoa precisa procurar em três lugares para entender o resultado.

**Proposta da Lauren**

```text
Buscar fatura    [ Filtros (2) ]
Março de 2026 · Vencidas

  Filtros
  ├─ Período       Março de 2026
  ├─ Status        Vencidas
  └─ Responsável   Todos

  [ Limpar ]          [ Aplicar ]
```

1. **Agrupar.** Manter a busca junto de **Filtros**. Reunir os atalhos de data, o intervalo personalizado, o status e o responsável no mesmo painel.
2. **Mostrar o que está ativo.** Manter o período e o status visíveis junto à lista. Ao remover o status, preservar março e atualizar o contador para **Filtros (1)**.
3. **Adaptar.** No desktop, abrir o painel ao lado do botão. No celular, acomodar os campos e as ações em uma área acessível por toque, inclusive com o teclado aberto.
4. **Verificar.** Cancelar uma alteração deve preservar a consulta anterior. Os registros exportados precisam corresponder aos filtros aplicados.

O exemplo usa confirmação por **Aplicar**. Se o produto já atualiza resultados a cada seleção, a Lauren preserva esse comportamento. [Consultar o plano de filtros](.agents/skills/magic-page-lauren/references/filters.md).

### O que o MAGIC procura

Para tirar a aparência genérica de IA, a Lauren revisa o texto e a estrutura juntos. Ela troca contrastes retóricos por instruções diretas, corta repetições e reserva os destaques para o que ajuda a decidir.

| Sinal na tela | Mudança que vale considerar |
| --- | --- |
| Slogans, frases de efeito e travessões decorativos | Escrever a ação ou o resultado diretamente. Um botão de exportação pode dizer **Baixar faturas em CSV**. |
| Dois cartões com o mesmo total | Conferir origem, período e unidade antes de reunir os dados. |
| Botões gigantes e estilos diferentes para a mesma ação | Reaproveitar o componente da marca e ajustar proporções com CSS. |
| Uma resposta que passa despercebida | Indicar o novo estado com texto claro e uma transição breve, respeitando a preferência por movimento reduzido. |
| Dados cortados e menus encobertos | Encontrar a causa no layout e testar o último item com toque e teclado. |

A revisão preserva o significado de códigos como `BR-497`, valores negativos, nomes próprios, classes CSS e atributos de acessibilidade.

<details>
<summary><strong>Como a Lauren escolhe o modo de experiência</strong></summary>

O modo depende do objetivo da pessoa naquela tela.

- **PERSUADE** ajuda quem avalia uma oferta a entender preço, condições e próximo passo.
- **OPERATE** organiza dados e ações para quem trabalha em dashboards, ERPs e CRMs.
- **READ** facilita localizar uma resposta e retomar a leitura em artigos e relatórios.
- **EXPERIENCE** valoriza a composição e a exploração em portfólios e galerias.

Uma página de preços e a tela de faturas do mesmo produto podem usar modos diferentes.

</details>

## `03` Fluxo de trabalho

```text
> entender o projeto
  └─ analisar a tela e a tarefa
> fazer 5 perguntas
  └─ apresentar o plano
> aguardar sua decisão
  ├─ ajustar  → revisar o plano
  ├─ cancelar → parar sem editar
  └─ aprovar  → editar e testar
> comparar antes e depois
  └─ relatar testes e pendências
```

**1. Entender.** A Lauren lê rotas, componentes, estilos, tokens, dependências, testes e referências visuais. Para criar ou alterar uma interface, faz **exatamente cinco perguntas em uma rodada**. Elas tratam do objetivo, da direção visual, da prioridade entre dispositivos, da intensidade da mudança e das restrições.

**2. Projetar.** Você pode responder parcialmente. A Lauren explicita as premissas e propõe um [plano de dez itens](.agents/skills/magic-page-lauren/references/planning.md) com diagnóstico, experiências por dispositivo, mudanças de código, riscos e critérios de aceite.

> Este é o plano de implementação da Magic Page Lauren. Deseja aprovar este modo de execução?
>
> **Aprovar e executar** · **Ajustar o plano** · **Cancelar**

**3. Implementar.** Só depois da aprovação, a Lauren modifica os componentes, o CSS e o JavaScript necessários. Ela reutiliza a arquitetura do produto e pede nova autorização se surgir uma mudança relevante fora do escopo.

**4. Comprovar.** A entrega relaciona cada problema ao arquivo alterado, ao comportamento esperado e à evidência obtida. O relatório distingue o que foi verificado, o que falhou e o que ainda precisa de teste.

<details>
<summary><strong>Exemplo de conversa sobre a tabela de faturas</strong></summary>

**Após selecionar a skill, você pede**

```text
TABLE
Melhore a consulta de faturas
no celular.
```

**A Lauren identifica uma tabela com largura mínima de 780 px e pergunta**

1. A prioridade é localizar uma fatura ou comparar vários saldos?
2. Mantemos a identidade atual ou destacamos mais os valores?
3. Você prefere começar pelo celular ou adaptar cada dispositivo separadamente?
4. O ajuste deve ser leve, moderado, profundo ou um redesign completo?
5. Quais colunas, ações ou integrações precisam permanecer intactas?

**Você responde**

> Quero comparar saldos. Preserve o azul, as quatro colunas e o botão Conferir. Não mexa na API.

**A Lauren propõe** manter a tabela, alinhar os valores à direita, permitir que nomes longos ocupem mais de uma linha e limitar a rolagem horizontal à região dos dados. O plano inclui testes de toque, teclado e acesso à última coluna. A edição aguarda sua decisão.

[Ver uma conversa com o plano completo](docs/USAGE.md)

</details>

## `04` Comandos

Selecione a skill e use os exemplos abaixo no chat. Se chamar apenas a skill, a Lauren inspeciona o projeto e começa pelas cinco perguntas.

| Objetivo | Pedido |
| --- | --- |
| Revisar a tela inteira | `MAGIC revise a tela de pedidos e sugira melhorias` |
| Priorizar intervenções | `SUGGEST por onde começo no financeiro?` |
| Agrupar controles | `FILTERS organize período e status na lista de vendas` |
| Planejar uma tela | `SHAPE cadastro de clientes` |
| Redesenhar um fluxo | `REDESIGN painel de cobranças` |
| Melhorar a tabela | `TABLE mantenha os saldos legíveis no celular` |
| Remover repetições | `DISTILL simplifique o resumo mensal` |
| Auditar qualidade | `AUDIT acessibilidade e desempenho do checkout` |
| Comparar versões | `VISUAL QA confira o pagamento antes e depois` |

<details>
<summary><strong>Consultar os 30 comandos por área</strong></summary>

| Área | Comandos |
| --- | --- |
| Revisão geral | `MAGIC` · `SUGGEST` · `CRITIQUE` · `AUDIT` · `VISUAL QA` |
| Contexto e design system | `INIT` · `DOCUMENT` · `EXTRACT` · `DESIGN SYSTEM` |
| Estrutura e navegação | `SHAPE` · `REDESIGN` · `LAYOUT` · `ONBOARD` |
| Dispositivos e dados | `RESPONSIVE` · `ADAPT` · `ADAPTIVE` · `TABLE` · `FILTERS` |
| Hierarquia e conteúdo | `DISTILL` · `CLARIFY` · `TYPESET` · `COLORIZE` |
| Direção visual | `BOLDER` · `QUIETER` · `DELIGHT` · `OVERDRIVE` |
| Interação e qualidade | `ANIMATE` · `HARDEN` · `OPTIMIZE` · `POLISH` |

No Codex, por exemplo, você pode enviar `$magic-page-lauren`, `$magic-page-lauren magic revise a tela de pedidos` ou `$magic-page-lauren responsive tabela de clientes`.

- **RESPONSIVE** corrige quebras em diferentes larguras.
- **ADAPT** ajusta um componente ao espaço e à forma de interação.
- **ADAPTIVE** desenha caminhos próprios para celular, tablet e desktop.
- **TABLE** preserva a comparação entre linhas, os dados essenciais e o acesso às ações.

[Consultar o objetivo, a referência e um exemplo de cada comando](docs/MODES.md)

</details>

## `05` Antes e depois

Em um teste com dados fictícios, a tabela de faturas ocupava **788 px em uma tela de 320 px**. A pessoa precisava arrastar a página para encontrar o saldo e a ação. Após a mudança, as quatro colunas couberam na tela.

| Antes · 320 px | Depois · 320 px |
| --- | --- |
| ![O nome do cliente é cortado e o saldo e a ação ficam fora da tela.](evals/evidence/invoices-before.png) | ![A fatura BR-497 mostra cliente, saldo de R$ 890,90 e botão Conferir.](evals/evidence/invoices-after.png) |

```text
> validação / faturas
  largura da página  788 → 320 px
  altura do botão     23 →  44 px
  mouse              BR-497
  teclado            BR-497
  toque emulado      BR-497
```

Com valores maiores, a rolagem ficou dentro da tabela. O teste confirmou que **Conferir** continuou retornando a fatura correta. [Ver medições, capturas e limitações](evals/RESULTS.md).

<details>
<summary><strong>O que a verificação visual consegue comprovar?</strong></summary>

A matriz de referência cobre **320 × 640**, **375 × 812**, **430 × 932**, **768 × 1024**, **1024 × 768**, **1440 × 900** e **1920 × 1080**. A Lauren também considera os pontos de quebra e a largura real dos componentes do produto.

Quando há uma prévia autorizada e um navegador disponível, a Lauren compara capturas equivalentes e testa interações. Uma imagem de um aplicativo nativo, canvas ou Flutter ajuda a identificar cortes e desalinhamentos. Ela não comprova navegação por teclado, semântica ou resposta ao toque.

O modo `CRITIQUE` avalia dez heurísticas e seis dimensões de UX. Sem evidência suficiente, a nota geral fica em aberto. A [auditoria de acessibilidade](.agents/skills/magic-page-lauren/references/accessibility.md) usa WCAG 2.2 AA como referência.

</details>

## `06` Por dentro da skill

| Parte | Função |
| --- | --- |
| [SKILL.md](.agents/skills/magic-page-lauren/SKILL.md) | Define o fluxo, os limites de edição e o encaminhamento dos pedidos. |
| [agents/openai.yaml](.agents/skills/magic-page-lauren/agents/openai.yaml) | Configura nome, descrição e sugestão inicial no Codex. |
| [references](.agents/skills/magic-page-lauren/references) | Reúne os guias que a Lauren consulta conforme a tarefa. |
| [scripts](.agents/skills/magic-page-lauren/scripts) | Oferece ferramentas opcionais para inspecionar o projeto, ordenar evidências e comparar imagens. |
| [evals](evals/README.md) | Contém 15 cenários de avaliação, exemplos e testes reproduzíveis. |

`INIT` registra público, tarefas e regras em `PRODUCT.md`. `DOCUMENT` reúne identidade, tokens e componentes em `DESIGN.md`. Você decide se a Lauren deve criar ou atualizar cada documento.

<details>
<summary><strong>Executar os testes da própria skill</strong></summary>

Na raiz deste repositório, prepare o [ambiente de validação](docs/INSTALLATION.md) com Python 3.11+, PyYAML, markdown-it-py, Playwright e Chromium. Depois, execute no terminal.

```sh
.venv/bin/python -IB scripts/validation/check.py
LAUREN_BROWSER=chromium .venv/bin/python -IB -m unittest discover -s evals/cases -v
```

Sem navegador, execute apenas os testes das ferramentas com a biblioteca padrão do Python.

```sh
python3 -IB -m unittest discover -s evals/cases -p test_tools.py -v
```

Os utilitários independentes aceitam Python 3.10+. O comparador local trabalha com HTML autocontido e bloqueia scripts da página. Para testar interações reais, use o navegador e o fluxo de testes do aplicativo.

[Arquitetura e exemplos dos utilitários](docs/ARCHITECTURE.md) · [Critérios de avaliação](evals/README.md)

</details>

[Instalação](docs/INSTALLATION.md) · [Guia de uso](docs/USAGE.md) · [Comandos](docs/MODES.md) · [Contribuir](docs/CONTRIBUTING.md) · [Histórico](CHANGELOG.md) · [Direitos de uso](LICENSE)
