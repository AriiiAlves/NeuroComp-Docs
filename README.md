# NeuroComp Docs

Notas pessoais sobre **computação aplicada à neurociência**, publicadas como site estático com **MkDocs + Material for MkDocs**. Conteúdo em português do Brasil, organizado em **tópicos** independentes.

Site: <https://ariiialves.github.io/NeuroComp-Docs/>

| Tópico | Pasta | Conteúdo |
|---|---|---|
| **Guia Técnico em EEG** | `docs/eeg/` | Neurociência do EEG, aquisição, dados (BIDS completo), visualização, análise (MNE-Python, Braindecode, trilha de 13 etapas testadas), pré-processamento e datasets (EEGDash, MOABB, OpenNeuro) |

## Uso rápido

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt     # site + bibliotecas de análise
make serve                                    # http://127.0.0.1:8000
make build                                    # build estrito em site/
make deploy                                   # publica no GitHub Pages
```

Para apenas visualizar/editar o site, basta `mkdocs-material` (`.venv/bin/pip install mkdocs-material`). As demais dependências servem para regenerar figuras/tabelas e testar o código do guia de EEG. Equações (MathJax) e diagramas (Mermaid) são carregados de CDN.

## Como o site é organizado

```text
mkdocs.yml                 ← configuração + nav: (um item de primeiro nível por tópico)
overrides/
├── home.html              ← página inicial: hero com ondas animadas + cartões de tópicos
└── main.html              ← extensões comuns a todas as páginas (menu de idioma)
docs/
├── index.md               ← página inicial: textos do hero (front matter) e seção "Sobre"
├── assets/                ← CSS/JS/favicon COMPARTILHADOS (home.css, home.js, traducao.js…)
├── eeg/                   ← tópico "Guia Técnico em EEG"
│   ├── index.md           ← página de entrada do tópico + front matter `topico:` (cartão)
│   ├── 01-neurociencia/ … ← seções (subpastas)
│   ├── assets/            ← figuras e dados do tópico
│   └── _gerado/           ← tabelas geradas por scripts (não editar à mão)
└── <novo-topico>/         ← seus próximos tópicos
scripts/
├── conteudo.py            ← cria e exclui tópicos e páginas (make novo-topico, excluir-pagina…)
├── hook_topicos.py        ← monta os cartões da página inicial a partir do nav:
├── hook_traducao.py       ← impede o tradutor automático de alterar código e fórmulas
└── gerar_*.py, testar_codigo.py   ← ferramentas do guia de EEG
```

Os **cartões da página inicial são automáticos**: cada seção de primeiro nível do `nav:` cujo `index.md` tem a chave `topico:` na front matter vira um cartão, com título, descrição, ícone, número de páginas e lista de subseções. A ordem dos cartões é a ordem do `nav:`.

## Criar um tópico

```bash
make novo-topico SLUG=aprendizado-de-maquina TITULO="Aprendizado de máquina" \
     DESCRICAO="Modelos, validação e interpretabilidade para dados neurais." \
     ICONE=material/robot COR="#26a69a"
```

Isso cria `docs/aprendizado-de-maquina/index.md` e acrescenta o tópico ao `nav:` (antes do marcador `# ── NOVOS TÓPICOS`). O cartão aparece na página inicial com o selo "em construção"; edite a front matter do `index.md` para ajustá-lo:

```yaml
---
topico:
  descricao: Uma ou duas frases sobre o tópico.   # obrigatório
  icone: material/robot        # opcional: qualquer ícone do Material (lista abaixo)
  cor: "#26a69a"               # opcional: cor de destaque do cartão
  status: em construção        # opcional: selo no cartão (apague quando estiver pronto)
---
```

Ícones: <https://squidfunk.github.io/mkdocs-material/reference/icons-emojis/> (use o nome no formato `material/nome`, `fontawesome/solid/nome`, `octicons/nome-24`…).

**Fazer à mão** (equivalente): crie `docs/<slug>/index.md` com a front matter acima e acrescente ao `nav:` do `mkdocs.yml`:

```yaml
  - Meu tópico:
      - <slug>/index.md
      - Primeira página: <slug>/primeira-pagina.md
```

## Criar uma página

```bash
make nova-pagina TOPICO=aprendizado-de-maquina TITULO="Validação cruzada"
```

Cria `docs/aprendizado-de-maquina/validacao-cruzada.md` e a coloca no fim do tópico no `nav:` (mova a linha para reordenar). Para agrupar páginas em subseções, crie subpastas e aninhe-as no `nav:`, como faz o guia de EEG. Toda página `.md` precisa estar no `nav:`; o build estrito avisa se alguma ficar de fora.

## Excluir um tópico ou uma página

```bash
make excluir-pagina PAGINA=aprendizado-de-maquina/validacao-cruzada.md
make excluir-topico SLUG=aprendizado-de-maquina
```

Os comandos mostram o que será removido e pedem confirmação: digite o nome do arquivo (sem `.md`) ou o slug do tópico. Para pular a confirmação, acrescente `CONFIRMAR=sim`. A entrada sai do `nav:` (e o cartão some da página inicial), e os arquivos **não são apagados de vez**: vão para `.lixeira/<data-hora>/`, junto com uma cópia do `mkdocs.yml` anterior. Para desfazer, copie-os de volta. Se outras páginas tinham links para o conteúdo excluído, o comando lista quais são; corrija-as antes do próximo `make build`. Quando não precisar mais das cópias, apague a pasta `.lixeira/`, que é ignorada pelo git.

## Comandos (`make help`)

| Comando | Ação |
|---|---|
| `make serve` | Servidor local com recarga automática |
| `make build` | Build estrito (falha em avisos e links quebrados) |
| `make deploy` | Publica o site no GitHub Pages (ramo `gh-pages`) |
| `make novo-topico` / `make nova-pagina` | Cria um tópico / uma página (veja acima) |
| `make excluir-topico` / `make excluir-pagina` | Exclui um tópico / uma página (com confirmação; cópias em `.lixeira/`) |
| `make figuras` / `make figuras-mne` | Guia de EEG: regenera figuras (sintéticas / com dados reais) |
| `make tabelas` | Guia de EEG: tabelas de montagens (MNE), BIDS (schema oficial) e modelos (Braindecode) |
| `make bibliografia` | Guia de EEG: regenera a bibliografia consolidada |
| `make testar` | Guia de EEG: executa o código Python das páginas |
| `make tudo` | Tudo do guia de EEG + build |

## Publicação (GitHub Pages)

`make deploy` constrói o site em modo estrito e o envia para o ramo `gh-pages`. Na primeira vez, ative em *Settings → Pages → Source: Deploy from a branch → `gh-pages` / `(root)`*. O endereço do site está em `site_url` no `mkdocs.yml`. Se o repositório for renomeado, atualize `site_url`, `repo_url` e `repo_name`, e o menu de idioma se ajusta sozinho.

## Tradução para inglês

O ícone de tradução no cabeçalho abre a página atual traduzida automaticamente pelo Google Tradutor. Só funciona no site publicado, porque o Google precisa acessar a página. Código, fórmulas e listas de canais são marcados com `translate="no"` durante o build (`scripts/hook_traducao.py`).

## Editando o Guia Técnico em EEG

Veja **[docs/eeg/referencias/como-editar.md](docs/eeg/referencias/como-editar.md)** (também publicado no site): estrutura, figuras, tabelas geradas, testes de código e convenções editoriais.

## Licenças dos dados usados

- PhysioNet EEG Motor Movement/Imagery (arquivo de exemplo em `docs/eeg/assets/dados/`): ODC-By 1.0. Schalk et al. (2004); Goldberger et al. (2000).
- ERP CORE: CC BY-SA 4.0. Kappenman et al. (2021).
- Sleep-EDF: ODC-By. Kemp et al. (2000).
- Datasets via EEGDash/MOABB: licença de cada dataset.
