# 2. Aquisição do EEG

!!! abstract "Resumo da seção"
    Registrar EEG é medir **diferenças de potencial de microvolts** na presença de interferências **milhões de vezes maiores** (rede elétrica, corpo como antena, movimento). A qualidade depende de uma cadeia: **interface pele-eletrodo** (impedância, potencial de meia-célula, ruído) → **amplificador diferencial** (CMRR, impedância de entrada, DRL, ruído de entrada) → **filtros analógicos** (anti-aliasing) → **conversor A/D** (taxa de amostragem, bits) → **armazenamento** com marcadores sincronizados. A **posição** dos eletrodos segue o sistema **10-20** e suas extensões (10-10, 10-5), e a forma de combinar canais (**montagem/referência**) determina o que se vê. **Nenhum pós-processamento recupera um sinal mal adquirido.**

## A cadeia de aquisição

```mermaid
flowchart TB
    subgraph CORPO["Do córtex ao eletrodo"]
      direction LR
      S["Fonte cortical<br/>(dipolo)"] --> T["Tecidos<br/>LCR, crânio, pele"]
      T --> E["Eletrodo + gel<br/>Ag/AgCl, Z_pele"]
      N3["EOG, EMG, ECG"] -.-> T
      N2["Movimento, suor"] -.-> E
    end
    subgraph INSTR["Instrumentação"]
      direction LR
      N1["Interferência 50/60 Hz"] -.-> C
      C["Cabo<br/>(blindagem / eletrodo ativo)"] --> A["Pré-amplificador<br/>diferencial<br/>CMRR, Z_in, DRL"]
      A --> F["Filtros analógicos<br/>passa-alta (AC) /<br/>anti-aliasing"]
      F --> D["ADC<br/>fs, bits, faixa dinâmica"]
    end
    subgraph REG["Registro"]
      direction LR
      I["Isolamento galvânico<br/>(segurança)"] --> R["Software de registro<br/>+ marcadores/eventos"]
      R --> FILE["Arquivo<br/>EDF/BDF/BrainVision…"]
    end
    CORPO --> INSTR --> REG
```

## Páginas desta seção

| Página | Conteúdo |
|---|---|
| [Fundamentos de eletricidade](fundamentos-eletricos.md) | Tensão, corrente, impedância, capacitância, divisor de tensão, filtros RC, decibéis, segurança elétrica |
| [Eletrodos e interface pele-eletrodo](eletrodos.md) | Eletroquímica, Ag/AgCl, polarização, gel, impedância, tipos (úmido, salino, seco, ativo, agulha, intracranianos) |
| [Amplificadores e digitalização](amplificadores.md) | Amplificador diferencial e de instrumentação, CMRR, DRL, CMS/DRL, ruído de entrada, ADC, Nyquist, bits, faixa dinâmica |
| [Teoria do ruído elétrico](teoria-do-ruido.md) | Ruído térmico, 1/f, de eletrodo, acoplamento capacitivo/indutivo, laços de terra, blindagem, SNR |
| [Sistema internacional 10-20](sistema-10-20.md) | Medidas, nomenclatura, 10-10 e 10-5, array IFCN de 25 eletrodos |
| [Montagens e referências](montagens.md) | Bipolar, referencial, média, Laplaciana, REST, montagens ACNS, localização por inversão de fase |
| [Catálogo de sistemas de eletrodos](catalogo-de-eletrodos.md) | **Todas as configurações** (10-20, 10-10, 10-5, BioSemi, EGI/HydroCel, EasyCap, Brain Products, MGH…) com **nomes de canais** |
| [Equipamentos](equipamentos.md) | Clínico × pesquisa × consumo, especificações a comparar, fabricantes |
| [Protocolo de coleta](protocolo-de-coleta.md) | Passo a passo: preparo, medição, colocação, impedância, ativações, documentação, checklist |
| [Artefatos](artefatos.md) | Fisiológicos e técnicos: como reconhecer, evitar e corrigir |
| [Sincronização e marcadores](sincronizacao.md) | TTL, porta paralela, LSL, fotodiodo, latência e *jitter* |
| [Normas clínicas](normas-clinicas.md) | Diretrizes ACNS, IFCN, ILAE, AASM; requisitos mínimos; laudo |

## Especificações de referência (resumo)

| Parâmetro | EEG clínico de rotina | Pesquisa (ERP/oscilações) | Observação |
|---|---|---|---|
| Nº de canais | 21–25 (10-20 + IFCN) | 32–256 | Localização de fontes: ≥ 64 |
| Taxa de amostragem | ≥ 256 Hz (ideal 500 Hz) | 500–2000 Hz | HFO: ≥ 2 kHz (intracraniano) |
| Resolução do ADC | ≥ 16 bits | 24 bits | Resolução efetiva < 0,5 µV |
| Ruído de entrada | < 1,5 µV pico a pico (0,5–100 Hz) | < 0,5–1 µV RMS | — |
| CMRR | > 100 dB | > 110 dB | — |
| Impedância de entrada | > 100 MΩ | > 1 GΩ | Permite impedâncias de eletrodo maiores |
| Impedância de eletrodo | < 5 kΩ (passivos) | < 5–10 kΩ passivos; < 25–50 kΩ ativos | Equilíbrio entre eletrodos importa |
| Filtro passa-alta (registro) | 0,1–0,5 Hz (ou DC) | DC ou 0,01–0,1 Hz | Filtrar mais tarde em software |
| Filtro passa-baixa (registro) | anti-aliasing a ~fs/4 | idem | — |

Fontes: Sinha et al. (2016, ACNS Guideline 1); Peltola et al. (2023, IFCN/ILAE); [Keil et al. (2014)](https://doi.org/10.1111/psyp.12147).

## Referências

1. Sinha SR, Sullivan L, Sabau D, et al. American Clinical Neurophysiology Society Guideline 1: minimum technical requirements for performing clinical electroencephalography. *J Clin Neurophysiol*. 2016;33(4):303–307. [doi:10.1097/WNP.0000000000000308](https://doi.org/10.1097/WNP.0000000000000308)
2. Peltola ME, Leitinger M, Halford JJ, et al. Routine and sleep EEG: minimum recording standards of the International Federation of Clinical Neurophysiology and the International League Against Epilepsy. *Epilepsia*. 2023;64(3):602–618. [doi:10.1111/epi.17448](https://doi.org/10.1111/epi.17448)
3. Keil A, Debener S, Gratton G, et al. Committee report: publication guidelines and recommendations for studies using electroencephalography and magnetoencephalography. *Psychophysiology*. 2014;51(1):1–21. [doi:10.1111/psyp.12147](https://doi.org/10.1111/psyp.12147)
4. Webster JG (ed). *Medical Instrumentation: Application and Design*. 4th ed. Wiley; 2010. ISBN 978-0-471-67600-3.
5. Usakli AB. Improvement of EEG signal acquisition: an electrical aspect for state of the art of front end. *Comput Intell Neurosci*. 2010;2010:630649. [doi:10.1155/2010/630649](https://doi.org/10.1155/2010/630649)
