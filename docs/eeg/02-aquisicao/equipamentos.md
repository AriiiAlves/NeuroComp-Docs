# Equipamentos

!!! abstract "Resumo"
    Equipamentos de EEG vão de **sistemas clínicos certificados** (vídeo-EEG, UTI, polissonografia) a **amplificadores de pesquisa** de alta densidade e baixo ruído, chegando a **dispositivos de consumo** (2–16 canais, eletrodos secos). A escolha depende da finalidade (diagnóstico, pesquisa, BCI, monitoramento), do número de canais, da qualidade do sinal, da mobilidade, da integração (triggers, LSL, EEG-fMRI, TMS) e da regulamentação. **Dispositivos de consumo não são equipamentos médicos** e têm limitações sérias de qualidade.

## Classes de equipamentos

| Classe | Canais | Eletrodos | Qualidade de sinal | Finalidade | Exemplos (fabricantes) |
|---|---|---|---|---|---|
| **Clínico (rotina, vídeo-EEG, UTI)** | 21–64 (+ poligráficos) | Copo + pasta/colódio; toucas | Alta; certificação médica | Diagnóstico, epilepsia, UTI, morte encefálica | Natus/Nicolet/Xltek, Nihon Kohden, Compumedics, Micromed, Cadwell, Deymed, Neurovirtual (BR), Meditron (BR) |
| **Polissonografia** | 6–16 EEG + EOG/EMG/ECG/respiração/SpO₂ | Copo, adesivos | Alta | Sono | Compumedics, Natus, Philips Alice, Neurovirtual, Nox |
| **Monitoramento de anestesia / UTI processado** | 1–4 (testa) | Adesivos | Moderada | Profundidade anestésica (BIS, SedLine, Entropy), aEEG neonatal | Medtronic (BIS), Masimo (SedLine), GE (Entropy), Natus (aEEG), Ceribell (UTI rápido) |
| **Pesquisa (alta densidade)** | 32–256 | Gel ativo/passivo, esponja | **Muito alta** (ruído < 0,5 µV RMS, 24 bits, DC) | ERP, oscilações, fontes, conectividade | BioSemi ActiveTwo, Brain Products (actiCHamp, BrainAmp, LiveAmp), ANT Neuro (eego), EGI/Magstim (GES/HydroCel), g.tec (g.HIamp, g.Nautilus), Neuroscan (Compumedics), mBrainTrain (Smarting) |
| **Móvel / sem fio de pesquisa** | 8–64 | Gel/seco | Alta a moderada | Mobile Brain/Body Imaging (MoBI), ambientes reais | LiveAmp, Smarting, g.Nautilus, eego sports, Cognionics/CGX |
| **Open-source / DIY** | 4–16 | Secos ou gel | Moderada | Ensino, BCI, prototipagem | OpenBCI (Cyton/Ganglion, ADS1299), FreeEEG32 |
| **Consumo** | 1–14 | Secos | **Baixa a moderada** | Meditação, *neurofeedback* de bem-estar, pesquisa exploratória | Muse (InteraXon), Emotiv (EPOC X, Insight), Neurosity Crown, Dreem (descontinuado) |
| **Compatível com RM** | 32–256 | Ag/AgCl com resistores limitadores | Alta (com remoção de artefato de gradiente/BCG) | EEG-fMRI | Brain Products BrainAmp MR, EGI MR |
| **Compatível com TMS** | 32–64 | Pellets baixos, eletrônica com recuperação rápida | Alta | TMS-EEG | BrainAmp DC/MR, NeurOne (Bittium), g.tec |
| **Intracraniano** | 64–256+ | ECoG/SEEG | Altíssima | Avaliação pré-cirúrgica, BCI invasiva | Natus Quantum, Nihon Kohden, Blackrock, Ripple |

## Especificações a comparar

| Especificação | Pergunta prática | Valores de referência |
|---|---|---|
| Número de canais e auxiliares | Preciso de fontes (≥ 64)? Tenho EOG/ECG/EMG? | Clínica 21–32; pesquisa 64–128 |
| Tipo de eletrodo | Tempo de preparo × qualidade × conforto | Gel ativo: ~20–40 min/64 canais; esponja: ~10 min |
| Ruído de entrada | Consigo ver ERPs pequenos e gama? | < 1 µV RMS |
| Resolução e faixa | Satura com offsets? DC? | 24 bits, ±300–400 mV |
| Taxa de amostragem máxima | ABR, HFO, TMS-EEG? | 500 Hz–20 kHz |
| CMRR | Ambiente com muito 50/60 Hz? | > 100–110 dB |
| Impedância de entrada | Posso usar eletrodos de alta impedância? | > 1 GΩ |
| Triggers | Quantos bits? Latência e *jitter*? | 8–16 bits TTL; *jitter* < 1 ms |
| Sincronização com software | LSL? SDK? | LSL nativo é uma grande vantagem |
| Formatos de exportação | EDF/BDF/BrainVision/XDF? | Prefira formatos abertos (BIDS) |
| Portabilidade e bateria | Coleta móvel/domiciliar? | Horas de autonomia, peso |
| Certificação | Uso clínico/diagnóstico? | ANVISA (BR), FDA 510(k), CE/MDR |
| Suporte e manutenção | Assistência local, peças, calibração | — |
| Custo total | Amplificador + toucas + gel + software + manutenção | — |

## Dispositivos de consumo: o que esperar

!!! warning "Limitações"
    - **Poucos canais em posições periféricas** (testa e orelhas): captam muito EOG e EMG.
    - **Eletrodos secos**: impedância alta, ruído e artefatos de movimento maiores.
    - **Sem acesso a dados brutos** em alguns modelos, ou com processamento proprietário.
    - **Taxas de amostragem baixas** (128–256 Hz) e filtros embutidos não documentados.
    - Métricas proprietárias ("foco", "calma") **sem validação científica independente** na maioria dos casos.

    Mesmo assim, em contextos controlados, alguns permitem medir alfa posterior, ERPs grandes (P300) e sono com validade razoável ([Krigolson et al., 2017](https://doi.org/10.3389/fnins.2017.00109)).

## Sistemas para contextos clínicos específicos

- **Vídeo-EEG de longa duração (EMU)**: vídeo sincronizado (infravermelho), 32–256 canais (incluindo intracraniano), detecção automática de crises e espículas, botão de evento.
- **EEG ambulatorial**: gravador portátil de 24–96 h, com vídeo domiciliar opcional.
- **cEEG em UTI**: trends quantitativos (*spectrogram/CSA*, aEEG, alfa/delta, BSI, *rhythmicity spectrogram*) e telemedicina.
- **EEG rápido (*rapid response*)**: faixas de testa ou toucas pré-montadas para início em minutos (ex.: Ceribell), com detecção de status por IA.

## Software de registro e análise associado

| Fabricante | Software de registro | Formato nativo |
|---|---|---|
| BioSemi | ActiView | **BDF** (24 bits) |
| Brain Products | BrainVision Recorder / Analyzer | **BrainVision** (.vhdr/.vmrk/.eeg) |
| ANT Neuro | eego | **CNT** (ANT) |
| EGI/Magstim | Net Station | **MFF** |
| Neuroscan | Curry / Acquire | CNT (Neuroscan), CDT |
| g.tec | g.Recorder | HDF5, GDF |
| Natus | NeuroWorks | .e (proprietário) → exporta EDF |
| Nihon Kohden | Neurofax | .EEG (proprietário) → exporta EDF |
| Micromed | SystemPlus | .TRC |
| OpenBCI | OpenBCI GUI | .txt/.csv, BDF; LSL |
| Genérico | **LabRecorder (LSL)** | **XDF** |

Formatos e leitura no MNE: [Formatos de arquivo](../03-dados/formatos.md).

## Referências

1. Sinha SR, Sullivan L, Sabau D, et al. American Clinical Neurophysiology Society Guideline 1: minimum technical requirements for performing clinical electroencephalography. *J Clin Neurophysiol*. 2016;33(4):303–307. [doi:10.1097/WNP.0000000000000308](https://doi.org/10.1097/WNP.0000000000000308)
2. Krigolson OE, Williams CC, Norton A, Hassall CD, Colino FL. Choosing MUSE: validation of a low-cost, portable EEG system for ERP research. *Front Neurosci*. 2017;11:109. [doi:10.3389/fnins.2017.00109](https://doi.org/10.3389/fnins.2017.00109)
3. Mathewson KE, Harrison TJL, Kizuk SAD. High and dry? Comparing active dry EEG electrodes to active and passive wet electrodes. *Psychophysiology*. 2017;54(1):74–82. [doi:10.1111/psyp.12536](https://doi.org/10.1111/psyp.12536)
4. Niso G, Romero E, Moreau JT, Araujo A, Krol LR. Wireless EEG: a survey of systems and studies. *NeuroImage*. 2023;269:119774. [doi:10.1016/j.neuroimage.2022.119774](https://doi.org/10.1016/j.neuroimage.2022.119774)
5. Gramann K, Gwin JT, Ferris DP, et al. Cognition in action: imaging brain/body dynamics in mobile humans. *Rev Neurosci*. 2011;22(6):593–608. [doi:10.1515/RNS.2011.047](https://doi.org/10.1515/RNS.2011.047)
6. Herman ST, Abend NS, Bleck TP, et al. Consensus statement on continuous EEG in critically ill adults and children, part I: indications. *J Clin Neurophysiol*. 2015;32(2):87–95. [doi:10.1097/WNP.0000000000000166](https://doi.org/10.1097/WNP.0000000000000166)
7. OpenBCI. *Cyton Biosensing Board* (documentação). [docs.openbci.com](https://docs.openbci.com/)
