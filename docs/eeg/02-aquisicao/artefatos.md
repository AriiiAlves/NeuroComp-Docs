# Artefatos

!!! abstract "Resumo"
    **Artefato** é qualquer sinal registrado que não se origina no cérebro. Artefatos **fisiológicos** vêm do próprio corpo (olhos, músculos, coração, suor, língua, movimento). **Técnicos** vêm de eletrodos, cabos, equipamento e ambiente (50/60 Hz, estalos, dispositivos). Reconhecê-los é a habilidade mais importante na leitura de EEG. Interpretar artefato como atividade cerebral leva a diagnósticos errados (por exemplo, "espículas" que são ECG ou movimento). A estratégia é **prevenir na coleta**, **marcar durante o registro** e **corrigir ou rejeitar na análise** (ICA, regressão, autoreject; ver [Pré-processamento](../06-preprocessamento/index.md)).

![Artefatos](../assets/figuras/artefatos.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Morfologia típica de artefatos comuns (sinais sintéticos com amplitudes realistas sobre um fundo de EEG de ~10–20 µV).
///

## Artefatos fisiológicos

| Artefato | Origem | Morfologia / frequência | Topografia | Como distinguir de atividade cerebral | Correção |
|---|---|---|---|---|---|
| **Piscada** | Córnea positiva (dipolo corneorretiniano ~10–100 mV) + pálpebra deslizando (fenômeno de Bell: o globo sobe) | Deflexão **positiva** (em referencial) de 100–500 µV, 200–400 ms, monofásica | **Fp1/Fp2** ≫ F3/F4 (decai rápido para trás), simétrica | Campo extremamente frontal; coincide com o EOG vertical; sem campo occipital | ICA (componente frontal clássico), regressão de EOG, rejeição |
| **Movimentos oculares horizontais** (sacadas) | Dipolo corneorretiniano girando | **Degraus** (ondas quadradas), polaridade **oposta** em F7 e F8 | F7/F8 (T7/T8) | Inversão F7 × F8; coincide com HEOG | ICA |
| **Movimentos oculares lentos** (sonolência) | Rolagem lenta dos olhos | Ondas lentas de 0,2–0,5 Hz, opostas em F7/F8 | F7/F8 | Sonolência (marcador de N1) | Não corrigir no sono (informativo) |
| **Flutter palpebral / tremor de pálpebra** | Pálpebras | Ritmo frontal de 3–10 Hz | Fp1/Fp2 | Pode imitar teta/alfa frontal; desaparece segurando as pálpebras | Observação visual, ICA |
| **Rastreamento ocular / ondas lambda** | Movimentos sacádicos na leitura | — | Occipital (lambda é cerebral, mas evocado por sacadas) | — | — |
| **Potencial de pico sacádico** (*saccadic spike potential*) | Músculos extraoculares no início da sacada | Transiente rápido (gama) de 20–40 ms | Periorbital, temporal | Pode imitar "gama induzido" ([Yuval-Greenberg et al., 2008](https://doi.org/10.1016/j.neuron.2008.03.027)) | ICA, rastreamento ocular, CSD |
| **EMG (músculo)** | Temporais, frontais, masseteres, occipitais, pescoço | Atividade **rápida** (20–300+ Hz), irregular, de alta amplitude; potenciais de unidade motora | **Temporais** (T7/T8, F7/F8), frontais, occipitais | Espectro largo, não rítmico, picos breves; aumenta ao apertar os dentes | Relaxamento, ICA (parcial), filtro passa-baixa (para leitura), rejeição |
| **Glossocinético** | Língua (ponta negativa em relação à base) | Delta (lento) difuso | Frontotemporal, difuso | Coincide com fala, mastigação, choro; teste: falar "la-la-la" | Instrução, rejeição |
| **ECG** | Campo elétrico do coração | Complexos **periódicos sincronizados ao QRS** (~1 Hz) | Esquerda, temporal e posterior; pior em **referências de orelha/mastoide**, pescoço curto, obesos | **Coincide com o canal de ECG** | ICA (componente cardíaco), referência média, `create_ecg_epochs` |
| **Pulso (balistocardiográfico)** | Eletrodo sobre artéria pulsátil | Onda lenta periódica, ~200–300 ms **após** o QRS | Um único eletrodo (temporal superficial) | Atrasada em relação ao ECG; restrita a um eletrodo | Reposicionar o eletrodo |
| **Suor** | Glândulas sudoríparas, mudança do potencial da pele | Ondas muito lentas (< 0,5 Hz), de alta amplitude, derivas | Frontal/temporal, vários eletrodos | Ambiente quente, ansiedade | Climatizar; passa-alta (0,1–0,5 Hz); abrasão leve |
| **Respiração** | Movimento da cabeça/cabos ou do tórax | Ondas lentas no ritmo respiratório | Eletrodos apoiados (occipitais em decúbito) | Sincronia com o canal respiratório | Ajustar apoio e cabos |
| **Movimento da cabeça/corpo** | Deslocamento de eletrodos e cabos | Grandes deflexões irregulares, saturação | Vários | Correlação com vídeo/acelerômetro | Rejeição; ASR em dados móveis |
| **Tremor** | Parkinsoniano (4–6 Hz), essencial (6–12 Hz) | Ritmo regular com componente mecânico | Eletrodos próximos ao segmento que treme | Coincide com o tremor no vídeo/EMG | Apoio, rejeição |
| **Soluço, sucção (neonatos), chupeta** | — | Transientes periódicos | — | Vídeo | Anotação |
| **Artefato de choro** | EMG + movimento + glossocinético | Misto | Difuso | — | Rejeição |

## Artefatos técnicos (não fisiológicos)

| Artefato | Origem | Morfologia | Pista | Correção |
|---|---|---|---|---|
| **Rede elétrica (50/60 Hz)** | Acoplamento capacitivo/indutivo | Senoide contínua de 50/60 Hz (e harmônicos) | Pico estreito no espectro; pior em canal com impedância alta | Impedância, terra, distância de fontes; notch/ZapLine |
| **Estalo de eletrodo (*electrode pop*)** | Mudança súbita da interface (bolha, gel seco, contato intermitente) | Salto **abrupto** com decaimento exponencial lento | **Um único eletrodo**, sem campo nos vizinhos | Refazer o eletrodo; interpolar |
| **Eletrodo solto / alta impedância** | Contato ruim | 50/60 Hz, deriva, sinal "achatado" ou ruidoso | Um canal destoa | Refazer; marcar como `bad` |
| **Movimento de cabo** | Triboeletricidade, indução | Deflexões irregulares, lentas | Vários canais do mesmo feixe | Fixar cabos |
| **Ponte de gel** | Excesso de eletrólito | Canais vizinhos idênticos | Correlação ~1; bipolar ~0 | Limpar; `compute_bridged_electrodes` |
| **Saturação / clipping** | Sinal fora da faixa do ADC | Topo achatado | Valor constante no limite | Reaplicar; amplificador DC de 24 bits |
| **Equipamentos médicos** | Bombas de infusão, ventiladores, camas pneumáticas, marca-passos, ECMO, bisturi elétrico | Picos periódicos ou ritmos espúrios (por exemplo, a bomba de infusão parece "espícula periódica") | Periodicidade não fisiológica; presente também em canais de referência | Identificar e afastar a fonte; anotar |
| **Celular / RF** | Rádio | Rajadas periódicas (ex.: GSM 217 Hz e sub-harmônicos) | Coincide com uso do aparelho | Afastar |
| **Estimulação luminosa (fotoelétrico)** | Luz incidindo sobre Ag/AgCl | Resposta na frequência do flash, frontal | Some ao cobrir o eletrodo | Distinguir de *photic driving* (occipital, cerebral) |
| **Gradiente de RM / BCG** (EEG-fMRI) | Campos variáveis do scanner, pulsação no campo B0 | Artefatos de mV, periódicos | Sincronia com fatias/TR e com o ECG | Subtração de templates (AAS), OBS |
| **TMS** (TMS-EEG) | Pulso magnético, contração muscular, deriva | Artefato de grande amplitude, de ms a dezenas de ms | Sincronizado ao pulso | Interpolação, ICA específica, SOUND/SSP-SIR |

## Estratégia geral

```mermaid
flowchart LR
    A["Prevenção<br/>preparo, impedância,<br/>instruções, ambiente"] --> B["Monitoramento<br/>EOG, ECG, EMG, vídeo,<br/>acelerômetro, anotações"]
    B --> C["Detecção<br/>visual + automática<br/>(limiares, PyPREP, autoreject)"]
    C --> D{"Artefato<br/>separável?"}
    D -- "Sim (ocular, cardíaco)" --> E["Correção<br/>ICA, regressão, SSP"]
    D -- "Não (movimento, EMG intenso)" --> F["Rejeição<br/>anotar BAD_ / descartar epochs"]
    D -- "Canal isolado" --> G["Marcar bad<br/>→ interpolar"]
```

!!! tip "Canais auxiliares fazem diferença"
    Registrar **EOG** (vertical: acima e abaixo de um olho; horizontal: cantos externos), **ECG** e, se possível, **EMG** e **acelerômetro** permite identificar e remover artefatos com muito mais confiança (ICA guiada por `find_bads_eog`/`find_bads_ecg`, regressão).

## Referências

1. Tatum WO, Dworetzky BA, Schomer DL. Artifact and recording concepts in EEG. *J Clin Neurophysiol*. 2011;28(3):252–263. [doi:10.1097/WNP.0b013e31821c3c93](https://doi.org/10.1097/WNP.0b013e31821c3c93)
2. Urigüen JA, Garcia-Zapirain B. EEG artifact removal—state-of-the-art and guidelines. *J Neural Eng*. 2015;12(3):031001. [doi:10.1088/1741-2560/12/3/031001](https://doi.org/10.1088/1741-2560/12/3/031001)
3. Croft RJ, Barry RJ. Removal of ocular artifact from the EEG: a review. *Neurophysiol Clin*. 2000;30(1):5–19. [doi:10.1016/S0987-7053(00)00055-1](https://doi.org/10.1016/S0987-7053(00)00055-1)
4. Goncharova II, McFarland DJ, Vaughan TM, Wolpaw JR. EMG contamination of EEG: spectral and topographical characteristics. *Clin Neurophysiol*. 2003;114(9):1580–1593. [doi:10.1016/S1388-2457(03)00093-2](https://doi.org/10.1016/S1388-2457(03)00093-2)
5. Muthukumaraswamy SD. High-frequency brain activity and muscle artifacts in MEG/EEG: a review and recommendations. *Front Hum Neurosci*. 2013;7:138. [doi:10.3389/fnhum.2013.00138](https://doi.org/10.3389/fnhum.2013.00138)
6. Yuval-Greenberg S, Tomer O, Keren AS, Nelken I, Deouell LY. Transient induced gamma-band response in EEG as a manifestation of miniature saccades. *Neuron*. 2008;58(3):429–441. [doi:10.1016/j.neuron.2008.03.027](https://doi.org/10.1016/j.neuron.2008.03.027)
7. Jung TP, Makeig S, Humphries C, et al. Removing electroencephalographic artifacts by blind source separation. *Psychophysiology*. 2000;37(2):163–178. [doi:10.1111/1469-8986.3720163](https://doi.org/10.1111/1469-8986.3720163)
8. Allen PJ, Josephs O, Turner R. A method for removing imaging artifact from continuous EEG recorded during functional MRI. *NeuroImage*. 2000;12(2):230–239. [doi:10.1006/nimg.2000.0599](https://doi.org/10.1006/nimg.2000.0599)
9. Plöchl M, Ossandón JP, König P. Combining EEG and eye tracking: identification, characterization, and correction of eye movement artifacts in electroencephalographic data. *Front Hum Neurosci*. 2012;6:278. [doi:10.3389/fnhum.2012.00278](https://doi.org/10.3389/fnhum.2012.00278)
10. Benbadis SR, Rielo DA. EEG artifacts. *Medscape Reference*; atualizado periodicamente. [emedicine.medscape.com/article/1140247-overview](https://emedicine.medscape.com/article/1140247-overview)
