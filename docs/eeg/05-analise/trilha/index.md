# Trilha de aprendizado: do básico ao avançado

!!! abstract "Sobre a trilha"
    São **13 etapas progressivas** com **código completo e executável**, testado automaticamente por `scripts/testar_codigo.py` contra as versões em [Instalação](../instalacao.md). Cada etapa usa **dados públicos** baixados automaticamente e traz: objetivo, conceitos, código comentado, interpretação dos resultados, armadilhas, exercícios e referências. O roteiro cobre as **principais atividades de um profissional de saúde ou pesquisador**: abrir e inspecionar exames, controlar qualidade, filtrar, medir ritmos e bandas, extrair ERPs, analisar ERD/ERS, avaliar conectividade, localizar fontes, testar hipóteses estatisticamente e construir classificadores (clássicos e de deep learning) para problemas clínicos.

## Mapa da trilha

```mermaid
flowchart LR
    subgraph B["Básico"]
      T1["01 Primeiro contato"] --> T2["02 Exploratória"] --> T3["03 Filtro e referência"]
    end
    subgraph I["Intermediário"]
      T4["04 Eventos e epochs"] --> T5["05 ERP"]
      T4 --> T6["06 Espectral"] --> T7["07 Tempo-frequência"]
    end
    subgraph A["Avançado"]
      T8["08 Conectividade"]; T9["09 Fontes"]; T10["10 Estatística"]
      T11["11 ML clássico"] --> T12["12 Deep learning"] --> T13["13 Casos clínicos"]
    end
    T3 --> T4
    T7 --> T8
    T5 --> T9
    T5 --> T10
    T7 --> T11
```

## Pré-requisitos

- Python básico (variáveis, listas, funções) e noções de NumPy.
- Ambiente instalado conforme [Instalação e ambiente](../instalacao.md).
- Recomendado: ler [A origem do sinal EEG](../../01-neurociencia/origem-do-sinal.md) e [Faixas de frequência](../../01-neurociencia/faixas-de-frequencia.md).

## Dados usados

| Etapas | Dataset | Conteúdo |
|---|---|---|
| 01–04, 06–08, 11 | **PhysioNet EEG Motor Movement/Imagery** ([Schalk et al., 2004](https://doi.org/10.1109/TBME.2004.827072)) | 109 sujeitos, 64 canais, 160 Hz; repouso de olhos abertos/fechados; movimento real e imaginado |
| 05, 10 | **ERP CORE: Flanker** ([Kappenman et al., 2021](https://doi.org/10.1016/j.neuroimage.2020.117465)) | 30 canais + EOG, 1024 Hz; estímulos congruentes/incongruentes; respostas |
| 09 | **fsaverage** (FreeSurfer) | Template de cérebro para fontes |
| 12 | **BCI Competition IV 2a** (via MOABB) | 22 canais, 4 classes de imagética motora |
| 13 | **Sleep-EDF** (PhysioNet) | Polissonografia com hipnograma |

## Como executar

Copie os blocos de código em sequência num script ou notebook (cada página é autocontida), ou rode a página inteira:

```bash
python scripts/testar_codigo.py 01-primeiro      # gera .testes/teste_01_primeiro_contato.py e executa
```

## Referências

1. Schalk G, McFarland DJ, Hinterberger T, Birbaumer N, Wolpaw JR. BCI2000: a general-purpose brain-computer interface (BCI) system. *IEEE Trans Biomed Eng*. 2004;51(6):1034–1043. [doi:10.1109/TBME.2004.827072](https://doi.org/10.1109/TBME.2004.827072)
2. Kappenman ES, Farrens JL, Zhang W, Stewart AX, Luck SJ. ERP CORE: An open resource for human event-related potential research. *NeuroImage*. 2021;225:117465. [doi:10.1016/j.neuroimage.2020.117465](https://doi.org/10.1016/j.neuroimage.2020.117465)
3. Kemp B, Zwinderman AH, Tuk B, Kamphuisen HAC, Oberyé JJL. Analysis of a sleep-dependent neuronal feedback loop: the slow-wave microcontinuity of the EEG. *IEEE Trans Biomed Eng*. 2000;47(9):1185–1194. [doi:10.1109/10.867928](https://doi.org/10.1109/10.867928)
4. Tangermann M, Müller KR, Aertsen A, et al. Review of the BCI Competition IV. *Front Neurosci*. 2012;6:55. [doi:10.3389/fnins.2012.00055](https://doi.org/10.3389/fnins.2012.00055)
