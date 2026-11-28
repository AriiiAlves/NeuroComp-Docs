# EEG-Docs: guia técnico de EEG

Site de consulta, prático e teórico, sobre eletroencefalografia, construído com **MkDocs + Material for MkDocs**. Conteúdo em português do Brasil, com referências técnicas em todas as páginas.

| Seção | Conteúdo |
|---|---|
| 1. Neurociência | Neurônio, sinapses, córtex, origem do sinal, oscilações, faixas, sono, ERPs, desenvolvimento, variantes, epilepsia, desordens neurológicas, neurodivergências, psiquiatria, fármacos |
| 2. Aquisição | Eletricidade, eletrodos, amplificadores/ADC, teoria do ruído, 10-20/10-10/10-5, montagens, **catálogo de todos os sistemas de eletrodos com nomes de canais**, equipamentos, protocolo, artefatos, sincronização, normas |
| 3. Dados | Formatos, **BIDS completo** (com tabelas geradas do schema oficial), HED, derivados, eventos/anotações/epochs, conversão, compartilhamento |
| 4. Visualização | Navegador do MNE, galeria de gráficos (dados reais), leitura clínica, **visualizador EDF no navegador** |
| 5. Análise | Referência do MNE-Python e do Braindecode + **trilha de 13 etapas testadas** |
| 6. Pré-processamento | Filtragem, ruído de linha, referência, canais ruins, ICA/ICLabel, rejeição (autoreject, ASR), reamostragem, pipelines, pipeline completo |
| 7. Datasets | **EEGDash** (API + tutorial), MOABB, OpenNeuro/NEMAR/DataLad, outros repositórios, catálogo |

## Uso rápido

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt     # site + bibliotecas de análise
make serve                                    # http://127.0.0.1:8000
make build                                    # site estático em site/
```

Para apenas visualizar/editar o site, basta `mkdocs-material`. O site gerado é estático: hospede a pasta `site/` em qualquer servidor (localmente: `python3 -m http.server -d site 8000`). Equações (MathJax) e diagramas (Mermaid) são carregados de CDN, portanto exigem internet no navegador. As demais dependências servem para regenerar figuras/tabelas e testar o código.

## Comandos (`make help`)

| Comando | Ação |
|---|---|
| `make serve` | Servidor local com recarga automática |
| `make build` | Build estrito (falha em links quebrados) |
| `make figuras` / `make figuras-mne` | Regenera figuras (sintéticas / com dados reais) |
| `make tabelas` | Regenera tabelas de montagens (MNE), BIDS (schema oficial) e modelos (Braindecode) |
| `make bibliografia` | Regenera a bibliografia consolidada |
| `make testar` | Executa o código Python das páginas |
| `make tudo` | Tudo acima + build |
| `make deploy` | Publica o site no GitHub Pages (ramo `gh-pages`) |

## Editando

Veja **[docs/referencias/como-editar.md](docs/referencias/como-editar.md)** (também publicado no site): estrutura, como adicionar páginas, figuras e referências, convenções editoriais.

## Licenças dos dados usados

- PhysioNet EEG Motor Movement/Imagery (arquivo de exemplo em `docs/assets/dados/`): ODC-By 1.0. Schalk et al. (2004); Goldberger et al. (2000).
- ERP CORE: CC BY-SA 4.0. Kappenman et al. (2021).
- Sleep-EDF: ODC-By. Kemp et al. (2000).
- Datasets via EEGDash/MOABB: licença de cada dataset.
