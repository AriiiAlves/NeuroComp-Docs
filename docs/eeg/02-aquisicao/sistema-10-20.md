# Sistema internacional 10-20 e extensões

!!! abstract "Resumo"
    O **sistema 10-20** ([Jasper, 1958](https://doi.org/10.1016/0013-4694(58)90053-1)) posiciona eletrodos a **10 % ou 20 %** de distâncias medidas entre marcos anatômicos: **násio (Nz), ínio (Iz) e pontos pré-auriculares (LPA/RPA)**. Letras indicam a região (**Fp, F, C, T, P, O**, mais A para auricular), **números ímpares = esquerda, pares = direita, "z" = linha média**, e os números crescem do centro para a lateral. As extensões **10-10** ([Chatrian et al., 1985](https://doi.org/10.1080/00029238.1985.11080163); ACNS 2006) e **10-5** ([Oostenveld & Praamstra, 2001](https://doi.org/10.1016/S1388-2457(00)00527-7)) acrescentam posições intermediárias (AF, FC, CP, PO, FT, TP…). A nomenclatura moderna renomeou **T3/T4/T5/T6 → T7/T8/P7/P8**.

## Marcos anatômicos

| Marco | Definição |
|---|---|
| **Násio (Nz)** | Depressão entre a testa e o nariz, no ponto de união dos ossos frontal e nasais |
| **Ínio (Iz)** | Protuberância occipital externa |
| **Pré-auricular (LPA/RPA)** | Depressão logo anterior ao trago (alguns sistemas usam o trago ou a junção zigomática) |

!!! note "Fiduciais e coordenadas"
    Na análise digital, **Nz, LPA e RPA** são os **fiduciais** que definem sistemas de coordenadas da cabeça (por exemplo, *head*/Neuromag e CapTrak: origem entre LPA e RPA, eixo x em direção a RPA, y em direção ao násio, z para cima). Veja [BIDS: coordenadas](../03-dados/bids-canais-eletrodos.md).

## Procedimento de medição (10-20 clássico, 21 eletrodos)

```mermaid
flowchart TD
    A["1. Linha média sagital<br/>Nz → Iz (comprimento total L)"] --> B["Marcar Fpz a 10% de Nz;<br/>Fz, Cz, Pz a 20% entre si;<br/>Oz a 10% de Iz"]
    B --> C["2. Linha coronal<br/>LPA → RPA passando por Cz (L')"]
    C --> D["T7 e T8 a 10% dos pontos pré-auriculares;<br/>C3 e C4 a 20% de T7/T8 e de Cz"]
    D --> E["3. Circunferência<br/>Fpz → T7 → Oz → T8 → Fpz, passando a 10% acima de Nz/Iz"]
    E --> F["Fp1/Fp2, F7/F8, T7/T8, P7/P8, O1/O2<br/>a 10%/20% da semi-circunferência"]
    F --> G["4. Pontos restantes<br/>F3/F4 (entre Fz e F7/F8), P3/P4 (entre Pz e P7/P8)"]
    G --> H["Conferir simetria; Cz é o cruzamento<br/>exato das linhas sagital e coronal"]
```

![Sistema 10-20: vista de cima e linha média sagital](../assets/figuras/sistema_1020.svg){ .fig loading=lazy }
/// caption
**Figura 1.** (A) Os eletrodos do sistema 10-20 (nomenclatura moderna) vistos de cima, com A1/A2 nos lóbulos auriculares. As linhas tracejadas são as três medidas da construção: a linha sagital (násio → ínio), a coronal (pré-auricular esquerdo → direito) e a circunferência que passa por Fpz, T7, Oz e T8. (B) Na linha sagital, Fpz e Oz ficam a 10 % do násio e do ínio, e Fz, Cz e Pz a intervalos de 20 %: daí o nome "10-20". Posições idealizadas numa cabeça esférica.
///

## Nomenclatura

### Letras (regiões)

| Prefixo | Região | Prefixo (10-10/10-5) | Região intermediária |
|---|---|---|---|
| **Fp** | Frontopolar | **AF** | Anterofrontal (entre Fp e F) |
| **F** | Frontal | **FC** | Frontocentral (entre F e C) |
| **C** | Central | **FT** | Frontotemporal (entre F e T) |
| **T** | Temporal | **CP** | Centroparietal |
| **P** | Parietal | **TP** | Temporoparietal |
| **O** | Occipital | **PO** | Parieto-occipital |
| **A** / **M** | Auricular (lóbulo) / Mastoide | **I** | Inion (Iz e cadeia inferior O9/O10) |
| **N** | Nasion (Nz) | **h** (10-5) | Posições "half" (FCC3h etc.) |

### Números

- **Ímpares = hemisfério esquerdo**, **pares = direito**, **z (zero) = linha média**.
- Aumentam do centro para fora: Fz → F1/F2 → F3/F4 → F5/F6 → F7/F8 → F9/F10.

### Nomenclatura antiga × moderna (ACNS 2006 / IFCN 2017)

| Antigo | Moderno | Motivo |
|---|---|---|
| T3 | **T7** | Coerência com a numeração 10-10 |
| T4 | **T8** | — |
| T5 | **P7** | A posição fica na linha parietal do 10-10 |
| T6 | **P8** | — |
| — | M1/M2 | Mastoides (≠ A1/A2, lóbulos) |

!!! warning "Arquivos antigos e exportados"
    Muitos EDF clínicos ainda usam **T3/T4/T5/T6** e rótulos como `EEG Fp1-REF` ou `EEG T3-LE`. Antes de aplicar uma montagem padrão no MNE, **renomeie** os canais. Veja exemplos na [Trilha 01](../05-analise/trilha/01-primeiro-contato.md).

## Sistema 10-10 (ACNS / "10 %")

Proposto por [Chatrian et al. (1985)](https://doi.org/10.1080/00029238.1985.11080163) e padronizado pela ACNS ([Acharya et al., 2016](https://doi.org/10.1097/WNP.0000000000000316), Guideline 2) com **~75 posições**, intercalando linhas a cada 10 %. A IFCN adotou a mesma nomenclatura.

![Sistema 10-10](../assets/figuras/sistema_1010.svg){ .fig loading=lazy width="560" }
/// caption
**Figura 2.** Posições do sistema 10-10 mais usadas (72). As cheias já existiam no 10-20; as vazadas foram acrescentadas, incluindo a cadeia temporal inferior (F9/F10, FT9/FT10, T9/T10, TP9/TP10, P9/P10), que fica no equador da cabeça, abaixo da circunferência do 10-20.
///

## Sistema 10-5 (Oostenveld & Praamstra, 2001)

Subdivide em 5 %, com até **345 posições** nominais (MNE `standard_1005`). Usa o sufixo **"h"** (*half*) para posições entre linhas, por exemplo **FCC3h** (entre FC3/C3, deslocado meia posição para o centro) e AFF1h. É a base de toucas de alta densidade (128–256 canais).

## Array padronizado da IFCN (25 eletrodos)

[Seeck et al. (2017)](https://doi.org/10.1016/j.clinph.2017.06.254) recomendaram, para EEG clínico, os 21 eletrodos do 10-20 **mais a cadeia temporal inferior**: **F9, F10, T9, T10, P9, P10** (com A1/A2 substituídos ou complementados). Isso aumenta a sensibilidade para descargas temporais basais e mesiais, que são frequentemente perdidas no 10-20 clássico.

| Array | Eletrodos |
|---|---|
| **10-20 clássico (21)** | Fp1 Fp2 F7 F3 Fz F4 F8 T7 C3 Cz C4 T8 P7 P3 Pz P4 P8 O1 O2 A1 A2 |
| **IFCN (25)** | Fp1 Fp2 F7 F3 Fz F4 F8 **F9 F10** T7 C3 Cz C4 T8 **T9 T10** P7 P3 Pz P4 P8 **P9 P10** O1 O2 |
| **Sono (AASM, mínimo)** | F3, F4, C3, C4, O1, O2, M1, M2 (+ E1, E2 para EOG; mento para EMG) |
| **Neonatal (ACNS, reduzido)** | Fp1 Fp2 C3 C4 T7 T8 O1 O2 Cz (+ ECG, respiração, EOG, EMG) |
| **Morte encefálica (ACNS)** | ≥ 16 canais com distâncias ≥ 10 cm |

## Variabilidade e precisão

- A posição real varia de ~0,5 a 1 cm entre aplicações e técnicos. Toucas reduzem a variabilidade de medição, mas dependem do tamanho correto.
- A correspondência eletrodo → estrutura cortical tem variabilidade interindividual de ~1–2 cm ([Koessler et al., 2009](https://doi.org/10.1016/j.neuroimage.2009.02.006); [Okamoto et al., 2004](https://doi.org/10.1016/j.neuroimage.2003.08.026)).
- Para localização de fontes, **digitalize** as posições reais: digitalizador eletromagnético (Polhemus), fotogrametria, scanner 3D ou digitalização por foto/vídeo.

## Referências

1. Jasper HH. The ten-twenty electrode system of the International Federation. *Electroencephalogr Clin Neurophysiol*. 1958;10:371–375. [doi:10.1016/0013-4694(58)90053-1](https://doi.org/10.1016/0013-4694(58)90053-1)
2. Klem GH, Lüders HO, Jasper HH, Elger C. The ten-twenty electrode system of the International Federation. *Electroencephalogr Clin Neurophysiol Suppl*. 1999;52:3–6. [PubMed](https://pubmed.ncbi.nlm.nih.gov/10590970/)
3. Chatrian GE, Lettich E, Nelson PL. Ten percent electrode system for topographic studies of spontaneous and evoked EEG activities. *Am J EEG Technol*. 1985;25(2):83–92. [doi:10.1080/00029238.1985.11080163](https://doi.org/10.1080/00029238.1985.11080163)
4. Oostenveld R, Praamstra P. The five percent electrode system for high-resolution EEG and ERP measurements. *Clin Neurophysiol*. 2001;112(4):713–719. [doi:10.1016/S1388-2457(00)00527-7](https://doi.org/10.1016/S1388-2457(00)00527-7)
5. Acharya JN, Hani AJ, Cheek J, Thirumala P, Tsuchida TN. American Clinical Neurophysiology Society Guideline 2: guidelines for standard electrode position nomenclature. *J Clin Neurophysiol*. 2016;33(4):308–311. [doi:10.1097/WNP.0000000000000316](https://doi.org/10.1097/WNP.0000000000000316)
6. Seeck M, Koessler L, Bast T, et al. The standardized EEG electrode array of the IFCN. *Clin Neurophysiol*. 2017;128(10):2070–2077. [doi:10.1016/j.clinph.2017.06.254](https://doi.org/10.1016/j.clinph.2017.06.254)
7. Koessler L, Maillard L, Benhadid A, et al. Automated cortical projection of EEG sensors: anatomical correlation via the international 10-10 system. *NeuroImage*. 2009;46(1):64–72. [doi:10.1016/j.neuroimage.2009.02.006](https://doi.org/10.1016/j.neuroimage.2009.02.006)
8. Okamoto M, Dan H, Sakamoto K, et al. Three-dimensional probabilistic anatomical cranio-cerebral correlation via the international 10-20 system oriented for transcranial functional brain mapping. *NeuroImage*. 2004;21(1):99–111. [doi:10.1016/j.neuroimage.2003.08.026](https://doi.org/10.1016/j.neuroimage.2003.08.026)
9. Berry RB, et al. *The AASM Manual for the Scoring of Sleep and Associated Events*. Version 3. American Academy of Sleep Medicine; 2023.
