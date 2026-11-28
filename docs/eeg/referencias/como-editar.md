# Como editar este guia

!!! abstract "Resumo"
    Este guia é um dos tópicos do **NeuroComp Docs**, um site **MkDocs + Material for MkDocs**. O conteúdo do guia está em **Markdown** em `docs/eeg/`, a navegação em `mkdocs.yml` (sob a entrada `Guia Técnico em EEG`), e as partes técnicas repetitivas (figuras, tabelas de montagens, campos BIDS, modelos do Braindecode, bibliografia) são **geradas por scripts Python** em `scripts/`. O código das páginas de análise é **testado automaticamente**. Para editar: altere o `.md`, rode `make serve` para pré-visualizar e `make build` para conferir o build estrito. Para criar **outro tópico** do site, veja o `README.md` na raiz do projeto (`make novo-topico`).

## Estrutura do projeto

```text
NeuroComp Docs (raiz do repositório)
├── mkdocs.yml                  ← configuração e NAVEGAÇÃO (ordem das páginas e dos tópicos)
├── Makefile                    ← atalhos: make serve | build | deploy | novo-topico | figuras | tabelas | testar
├── requirements.txt            ← dependências (site + análise)
├── README.md / CLAUDE.md       ← instruções para pessoas e para assistentes de código
├── SPECS.md                    ← especificação original deste guia
├── overrides/home.html         ← modelo da página inicial (hero animado + cartões de tópicos)
├── scripts/
│   ├── gerar_figuras.py        ← figuras didáticas (simulações, sinais sintéticos, modelo direto)
│   ├── gerar_figuras_mne.py    ← figuras com dados reais (PhysioNet EEGBCI)
│   ├── gerar_tabelas.py        ← montagens (MNE), campos BIDS (schema oficial), modelos Braindecode
│   ├── gerar_bibliografia.py   ← bibliografia consolidada a partir das páginas do guia
│   ├── testar_codigo.py        ← executa os blocos ```python das páginas
│   ├── novo_topico.py          ← cria a estrutura de um novo tópico do site
│   └── hook_*.py               ← extensões do build (cartões de tópicos, proteção contra tradução)
├── docs/
│   ├── index.md                ← página inicial do site
│   ├── assets/                 ← CSS, JS e favicon COMPARTILHADOS por todos os tópicos
│   │   ├── css/extra.css, css/home.css
│   │   └── js/                 ← MathJax, visualizador EEG, tradução, animação da página inicial
│   └── eeg/                    ← ESTE GUIA
│       ├── index.md, como-usar.md
│       ├── 01-neurociencia/ … 07-datasets/, referencias/   ← uma pasta por seção
│       ├── _gerado/            ← tabelas geradas (incluídas com --8<--; NÃO editar à mão)
│       └── assets/
│           ├── figuras/        ← figuras geradas (SVG)
│           └── dados/          ← arquivo EDF de exemplo do visualizador
├── site/                       ← saída do build (não versionar)
└── .testes/                    ← scripts e logs dos testes de código (não versionar)
```

## Tarefas comuns

=== "Editar texto"

    Abra o `.md` correspondente em `docs/eeg/` e edite. Pré-visualize com:
    ```bash
    make serve          # http://127.0.0.1:8000 (recarrega a cada alteração)
    ```

=== "Adicionar uma página"

    1. Crie `docs/eeg/<secao>/minha-pagina.md` começando com `# Título`.
    2. Acrescente-a ao `nav:` do `mkdocs.yml`, na posição desejada:
       ```yaml
       - Guia Técnico em EEG:
           - 2. Aquisição:
               - Minha página: eeg/02-aquisicao/minha-pagina.md
       ```
    3. Inclua uma seção `## Referências` com itens numerados (`1. Autor. Título. *Revista*. Ano;vol:pág. [doi:...](https://doi.org/...)`).
    4. Rode `make bibliografia` para atualizar a bibliografia consolidada.

=== "Adicionar uma figura"

    1. Em `scripts/gerar_figuras.py`, crie uma função `fig_minha()` que termine com `salvar(fig, "minha_figura")`.
    2. Registre-a em `FIGURAS = {..., "minha": fig_minha}`.
    3. Rode `python scripts/gerar_figuras.py minha`.
    4. Use na página:
       ```markdown
       ![Descrição](../assets/figuras/minha_figura.svg){ .fig loading=lazy }
       /// caption
       **Figura N.** Legenda.
       ///
       ```

=== "Atualizar tabelas geradas"

    ```bash
    make tabelas        # montagens (MNE), BIDS (bidsschematools), modelos (braindecode)
    ```
    Depois de atualizar as bibliotecas (`pip install -U mne bidsschematools braindecode`), as tabelas refletem automaticamente as novas versões.

=== "Testar o código das páginas"

    ```bash
    make testar                                       # trilha + pré-processamento + datasets
    python scripts/testar_codigo.py 05-erp            # uma página
    python scripts/testar_codigo.py --pasta docs/eeg/06-preprocessamento
    ```
    Blocos que não devem rodar (GPU, dados credenciados, janelas 3D) começam com `# nao-executar`.

## Recursos de formatação disponíveis

| Recurso | Sintaxe |
|---|---|
| Caixas | `!!! note "Título"`, `!!! tip`, `!!! warning`, `!!! danger`, `!!! abstract`, `??? example` (recolhível) |
| Abas | `=== "Aba 1"` (conteúdo indentado) |
| Equações | `\( inline \)` e `\[ bloco \]` (MathJax) |
| Diagramas | bloco ` ```mermaid ` (flowchart, sequenceDiagram, classDiagram, mindmap) |
| Tabelas | Markdown padrão |
| Teclas | `++ctrl+c++` |
| Selos | `<span class="badge req">OBRIGATÓRIO</span>` (`req`, `rec`, `opt`, `ev-a`, `ev-b`, `ev-c`) |
| Inclusão de arquivo | `--8<-- "eeg/_gerado/arquivo.md"` |
| Legenda de figura | bloco `/// caption` … `///` após a imagem |

## Convenções editoriais

- **Idioma**: português do Brasil; termos técnicos consagrados em inglês em itálico na primeira ocorrência.
- **Unidades**: SI; µV, Hz, ms, kΩ. Vírgula decimal no texto, ponto decimal no código.
- **Referências**: preferir artigos revisados por pares, diretrizes (ACNS, IFCN, ILAE, AASM), especificações (BIDS) e documentação oficial; incluir DOI quando existir. Na dúvida sobre um DOI, use um link do PubMed.
- **Código**: autocontido por página (baixa os próprios dados), executável e testado.
- **Evidência clínica**: indicar o nível com os selos <span class="badge ev-a">ESTABELECIDO</span> <span class="badge ev-b">PROMISSOR</span> <span class="badge ev-c">EXPERIMENTAL</span>.

## Publicar

```bash
make build                       # gera site/ (HTML estático) e falha se houver avisos
make deploy                      # publica no GitHub Pages (ramo gh-pages)
```

## Referências

1. MkDocs. *Project documentation with Markdown*. [mkdocs.org](https://www.mkdocs.org)
2. Material for MkDocs. *Reference*. [squidfunk.github.io/mkdocs-material/reference](https://squidfunk.github.io/mkdocs-material/reference/)
3. PyMdown Extensions. *Snippets, Blocks (caption), Arithmatex, SuperFences*. [facelessuser.github.io/pymdown-extensions](https://facelessuser.github.io/pymdown-extensions/)
4. Mermaid. *Diagramming and charting tool*. [mermaid.js.org](https://mermaid.js.org)
5. MathJax. [mathjax.org](https://www.mathjax.org)
