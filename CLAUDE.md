# CLAUDE.md: instruções para assistentes de código neste projeto

## O que é
**NeuroComp Docs**: site estático de notas pessoais sobre computação aplicada à neurociência (português do Brasil), feito com MkDocs + Material for MkDocs. O conteúdo é dividido em **tópicos** (uma pasta por tópico em `docs/<topico>/`). O primeiro tópico é o **Guia Técnico em EEG** (`docs/eeg/`). Visão geral e fluxo de trabalho em `README.md`.

## Ambiente
- Python em `.venv/` (use `.venv/bin/python`, `.venv/bin/mkdocs`). Dependências em `requirements.txt`.
- Dados de exemplo baixados para `~/mne_data` (MNE, MOABB) e para `.testes/<pagina>/` (EEGDash).

## Comandos
- `make serve`: pré-visualização. `make build`: build estrito (deve terminar sem avisos). `make deploy`: publica no GitHub Pages.
- `make new-topic SLUG=... TITLE="..."` e `make new-page TOPIC=... TITLE="..."`: criam arquivos e entradas no `nav:`. `make delete-topic SLUG=...` e `make delete-page PAGE=topico/arquivo.md` removem (pedem confirmação, ou `CONFIRM=yes`; os arquivos vão para `.lixeira/`). Tudo em `scripts/conteudo.py`. Os nomes dos comandos, parâmetros e chaves de front matter são em inglês; o conteúdo do site, em português.
- Guia de EEG: `make tables`, `make figures`, `make figures-mne`, `make citations`, `make bibliography` regeneram conteúdo derivado; `.venv/bin/python scripts/testar_codigo.py [filtro] [--pasta docs/eeg/...]` executa os blocos ```python de cada página como um script.

## Estrutura
- `docs/index.md` + `overrides/home.html`: página inicial (hero animado: `docs/assets/js/home.js`, `docs/assets/css/home.css`). Os cartões de tópicos são gerados por `scripts/hook_topicos.py` a partir do `nav:` e da front matter `topic:` (`description`, `icon`, `color`, `status`) de cada `docs/<topico>/index.md`; não os escreva à mão.
- `overrides/main.html` + `docs/assets/js/traducao.js`: menu de idioma (tradução automática via Google Tradutor, baseada em `site_url`).
- `docs/assets/`: só recursos compartilhados pelo site inteiro. Figuras e dados de um tópico ficam em `docs/<topico>/assets/`.

## Regras ao editar (todo o site)
1. Toda página nova precisa entrar no `nav:` do `mkdocs.yml`, dentro do seu tópico. Novos tópicos entram acima do marcador `# ── NEW TOPICS`.
2. Sub-itens de lista podem usar 2 espaços de recuo: `scripts/hook_listas.py` os converte para os 4 que o Python-Markdown exige.
3. Links internos são relativos entre arquivos `.md` (o MkDocs os converte). O build estrito acusa links quebrados.
4. Não reescreva o conteúdo autoral dos tópicos que o usuário escreve: ajuste estrutura e formatação apenas quando pedido.
5. Selos de autoria (`scripts/hook_ia.py`): `ai: true` ("AI Generated") ou `handwritten: true` ("Hand-Written", conteúdo escrito pelo usuário); `ai_note:`/`handwritten_note:` opcionais. No bloco `topic:` do `index.md`, o selo aparece só no cartão da página inicial; na front matter de uma página, aparece abaixo do título (páginas não herdam o selo do tópico). Ao criar um tópico gerado por IA, marque-o com `ai: true`; não marque como IA textos do usuário.

## Regras do Guia Técnico em EEG (`docs/eeg/`)
1. **Não edite `docs/eeg/_gerado/`** nem `docs/eeg/referencias/bibliografia.md` à mão: são gerados por `scripts/`. Snippets são incluídos com `--8<-- "eeg/_gerado/arquivo.md"`.
2. Toda página termina com `## Referências` (lista numerada; DOI quando houver). Citações no texto ("Autor et al., 2010", "Autor (2010)") viram links para o artigo: rode `make citations` depois de escrever texto ou mudar referências (o script casa cada citação com a lista da própria página e relata as que não casou). Depois, `make bibliography`.
3. Código nas páginas da trilha (`docs/eeg/05-analise/trilha`), do pré-processamento (`docs/eeg/06-preprocessamento`) e dos datasets (`docs/eeg/07-datasets`) deve ser **autocontido e executável**. Blocos que não devem rodar começam com `# nao-executar`. Após alterar código, rode o teste da página.
4. Figuras: crie funções no módulo da seção em `scripts/figuras/` (`neuro.py`, `aquisicao.py`, `dados.py`, `analise.py`, `preproc.py`; registre no `FIGURAS` do módulo, que `scripts/gerar_figuras.py` agrega; primitivas de desenho em `figuras/desenho.py`). Saída em `docs/eeg/assets/figuras/`; referencie `../assets/figuras/<nome>.svg` com `{ .fig loading=lazy }` e uma legenda `/// caption` com **Figura N.** Prévia em PNG: `EEG_FIG_PREVIA=<pasta> .venv/bin/python scripts/gerar_figuras.py <nome>`.
5. Confira as APIs contra as versões instaladas (`inspect.signature`) antes de documentar funções.
6. Ao relatar resultados numéricos nas páginas, use os valores obtidos nos testes (logs em `.testes/*.log`).
