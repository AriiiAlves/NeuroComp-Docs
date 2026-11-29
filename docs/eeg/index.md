---
# Cartão deste tópico na página inicial (ver scripts/hook_topicos.py)
topic:
  description: >-
    Guia de referência, teórico e prático, sobre eletroencefalografia: da biofísica
    do neurônio ao deep learning, passando por aquisição, BIDS, visualização,
    pré-processamento, análise com MNE-Python e Braindecode, e busca de datasets.
  icon: material/brain
  color: "#5c6bc0"
  ai: true
  ai_note: "Gerado com o Claude Opus 5.5."
---

# Guia Técnico em EEG

**Um guia de consulta, prático e teórico, sobre EEG** — da biofísica do neurônio ao *deep learning*, passando por aquisição, padrões de dados (BIDS), visualização, pré-processamento e busca de datasets públicos. Cada página traz suas **referências técnicas** (artigos revisados por pares, diretrizes clínicas, especificações e documentação oficial), de modo que o leitor não precise buscar fontes externas para fundamentar o que lê.

!!! info "Para quem é este guia"
    - **Médicos e profissionais de saúde** (neurologia, neurofisiologia clínica, psiquiatria, pediatria, medicina do sono, terapia intensiva) que querem entender o sinal em profundidade e conduzir suas próprias análises quantitativas.
    - **Pesquisadores e estudantes** de neurociência, engenharia biomédica, psicologia e ciência de dados.
    - **Engenheiros e desenvolvedores** que constroem *pipelines*, equipamentos ou modelos de aprendizado de máquina para EEG.

## Mapa do guia

<div class="grid cards" markdown>

-   :material-brain:{ .lg .middle } **1. Neurociência**

    ---

    Neurônio, potenciais de membrana, sinapses, córtex, **origem física do sinal**, geração de oscilações, faixas de frequência, sono, ERPs, desenvolvimento, epilepsia, desordens neurológicas, **neurodivergências**, transtornos psiquiátricos e fármacos.

    [:octicons-arrow-right-24: Começar](01-neurociencia/index.md)

-   :material-sine-wave:{ .lg .middle } **2. Aquisição**

    ---

    Eletricidade aplicada, eletrodos, amplificadores, ADC, **teoria do ruído**, sistema 10-20/10-10/10-5, montagens, **catálogo completo de sistemas de eletrodos com nomes de canais**, equipamentos, protocolo de coleta, artefatos e normas.

    [:octicons-arrow-right-24: Coletar](02-aquisicao/index.md)

-   :material-folder-table:{ .lg .middle } **3. Dados**

    ---

    Formatos (EDF, BDF, BrainVision, EEGLAB, FIF…), **BIDS completo** (hierarquia, entidades, cada JSON/TSV, eventos, HED, derivados), eventos × anotações × **epochs**, conversão, validação e compartilhamento.

    [:octicons-arrow-right-24: Organizar](03-dados/index.md)

-   :material-chart-line:{ .lg .middle } **4. Visualização**

    ---

    Navegador interativo do MNE, galeria de gráficos (PSD, topomapas, ERPs, TFR, 3D), leitura visual clínica e um **visualizador de EDF que roda no próprio navegador**.

    [:octicons-arrow-right-24: Visualizar](04-visualizacao/index.md)

-   :material-language-python:{ .lg .middle } **5. Análise**

    ---

    Referência das funções principais do **MNE-Python** e do **Braindecode** + **trilha de 13 etapas** do básico ao avançado: exploração, ERPs, espectro, tempo-frequência, conectividade, fontes, estatística, ML e deep learning, casos clínicos.

    [:octicons-arrow-right-24: Analisar](05-analise/index.md)

-   :material-filter-cog:{ .lg .middle } **6. Pré-processamento**

    ---

    Filtragem digital (teoria e prática), ruído de linha, referência, canais ruins (PyPREP), **ICA + ICLabel**, autoreject, reamostragem, pipelines padronizados e um **pipeline completo comentado**.

    [:octicons-arrow-right-24: Limpar](06-preprocessamento/index.md)

-   :material-database-search:{ .lg .middle } **7. Datasets**

    ---

    **EEGDash** (API de busca e carregamento de centenas de datasets BIDS), MOABB, OpenNeuro/NEMAR/DataLad, PhysioNet, TUH, e um catálogo de datasets de referência.

    [:octicons-arrow-right-24: Buscar](07-datasets/index.md)

-   :material-book-open-variant:{ .lg .middle } **Referências**

    ---

    Bibliografia consolidada de todas as páginas, glossário técnico e instruções para editar e estender este guia.

    [:octicons-arrow-right-24: Consultar](referencias/index.md)

</div>

## Fluxo de trabalho completo com EEG

O guia segue a ordem natural de um projeto de EEG. Use o diagrama para saltar à etapa que lhe interessa.

```mermaid
flowchart TB
    subgraph ORIGEM["Do cérebro ao arquivo"]
      direction LR
      A["🧠 Fisiologia<br/>o que gera o sinal"] --> B["🔌 Aquisição<br/>eletrodos, amplificador"]
      B --> C["💾 Dados brutos<br/>EDF / BDF / BrainVision"]
      C --> D["📁 Organização<br/>BIDS + eventos + HED"]
    end
    subgraph USO["Do arquivo ao resultado"]
      direction LR
      E["🧹 Pré-processamento<br/>filtro, referência, ICA"] --> F["👁️ Visualização<br/>inspeção e controle de qualidade"]
      F --> G["📊 Análise<br/>ERP, espectro, TFR,<br/>conectividade, fontes"]
      G --> H["🤖 Modelagem<br/>estatística, ML, deep learning"]
      H --> I["📤 Compartilhamento<br/>OpenNeuro / NEMAR / EEGDash<br/>(↺ reuso por outros grupos)"]
    end
    ORIGEM --> USO
    click A "01-neurociencia/"
    click B "02-aquisicao/"
    click D "03-dados/"
    click E "06-preprocessamento/"
    click F "04-visualizacao/"
    click G "05-analise/"
    click I "07-datasets/"
```

## Ferramentas principais adotadas

| Função | Ferramenta | Por que esta |
|---|---|---|
| Biblioteca central de EEG | [MNE-Python](https://mne.tools) | Padrão de fato em Python; cobre leitura, pré-processamento, visualização, tempo-frequência, fontes e estatística ([Gramfort et al., 2013](https://doi.org/10.3389/fnins.2013.00267)). |
| Visualização interativa | `raw.plot()` + [mne-qt-browser](https://github.com/mne-tools/mne-qt-browser) | Navegador de sinais rápido, com anotação, marcação de canais ruins e projeções. |
| Pré-processamento | MNE + [PyPREP](https://pyprep.readthedocs.io), [autoreject](https://autoreject.github.io), [MNE-ICALabel](https://mne.tools/mne-icalabel) | Implementações validadas de PREP, rejeição automática e classificação de ICs. |
| Deep learning | [Braindecode](https://braindecode.org) | Modelos de referência (ShallowFBCSPNet, Deep4Net, EEGNet, EEG Conformer, foundation models) integrados ao MNE e ao PyTorch. |
| Padrão de dados | [BIDS](https://bids-specification.readthedocs.io) + [MNE-BIDS](https://mne.tools/mne-bids) | Padrão internacional para organizar e compartilhar dados de EEG ([Pernet et al., 2019](https://doi.org/10.1038/s41597-019-0104-8)). |
| Busca de datasets | [EEGDash](https://github.com/eegdash/EEGDash) | API de consulta a metadados de centenas de datasets (OpenNeuro/NEMAR) com carregamento direto no Braindecode. |

!!! warning "Aviso clínico"
    Este guia tem finalidade **educacional e de referência técnica**. Não substitui formação em neurofisiologia clínica, laudo por especialista habilitado ou diretrizes institucionais. Algoritmos de análise quantitativa e modelos de IA apresentados aqui **não são dispositivos médicos certificados**.

## Convenções usadas no guia

- **Unidades**: o MNE armazena EEG em **volts** (V); gráficos e textos usam **microvolts** (µV = 10⁻⁶ V).
- **Polaridade**: em EEG clínico a convenção é **negativo para cima**; em pesquisa (ERP) predomina positivo para cima. Cada figura indica a convenção usada.
- **Código**: os exemplos usam Python ≥ 3.10, MNE ≥ 1.8 e Braindecode ≥ 1.0; as versões testadas estão em [Instalação e ambiente](05-analise/instalacao.md).
- **Níveis de evidência** em temas clínicos: <span class="badge ev-a">ESTABELECIDO</span> uso clínico consolidado / diretrizes; <span class="badge ev-b">PROMISSOR</span> replicado, sem uso clínico rotineiro; <span class="badge ev-c">EXPERIMENTAL</span> achados inconsistentes ou preliminares.

## Referências

1. Gramfort A, Luessi M, Larson E, et al. MEG and EEG data analysis with MNE-Python. *Front Neurosci*. 2013;7:267. [doi:10.3389/fnins.2013.00267](https://doi.org/10.3389/fnins.2013.00267)
2. Pernet CR, Appelhoff S, Gorgolewski KJ, et al. EEG-BIDS, an extension to the brain imaging data structure for electroencephalography. *Sci Data*. 2019;6:103. [doi:10.1038/s41597-019-0104-8](https://doi.org/10.1038/s41597-019-0104-8)
3. Schirrmeister RT, Springenberg JT, Fiederer LDJ, et al. Deep learning with convolutional neural networks for EEG decoding and visualization. *Hum Brain Mapp*. 2017;38(11):5391–5420. [doi:10.1002/hbm.23730](https://doi.org/10.1002/hbm.23730)
4. Schomer DL, Lopes da Silva FH (eds). *Niedermeyer's Electroencephalography: Basic Principles, Clinical Applications, and Related Fields*. 7th ed. Oxford University Press; 2018. ISBN 978-0-19-022848-4.
5. Nunez PL, Srinivasan R. *Electric Fields of the Brain: The Neurophysics of EEG*. 2nd ed. Oxford University Press; 2006. ISBN 978-0-19-505038-7.
