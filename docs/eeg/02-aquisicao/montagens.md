# Montagens e referências

!!! abstract "Resumo"
    Todo canal de EEG é uma **diferença de potencial** entre dois pontos. Não existe "potencial absoluto". A **referência** determina o que cada canal representa e muda amplitudes, polaridades e topografias. **Montagem** é o arranjo de pares exibidos. **Bipolar** (cadeias de eletrodos adjacentes, como a "dupla banana") destaca gradientes locais e localiza por **inversão de fase**. **Referencial** (todos contra um ponto, a média ou as orelhas) preserva a forma e amplitude de campos amplos e localiza pela **amplitude máxima**. Com dados digitais, a montagem é escolhida **depois** da coleta, desde que a referência de registro seja comum a todos os canais.

## Fundamentos

Cada canal registrado: \(V_i^{reg} = \phi_i - \phi_{ref}\), onde \(\phi\) é o potencial (desconhecido) em relação ao "infinito".

**Re-referenciamento** para uma nova referência \(r\):

\[
V_i^{(r)} = V_i^{reg} - V_r^{reg}
\]

**Referência média comum (CAR):**

\[
V_i^{(avg)} = V_i^{reg} - \frac{1}{M}\sum_{j=1}^{M} V_j^{reg}
\]

**Montagem bipolar** entre eletrodos \(a\) e \(b\): \(V_{a-b} = V_a^{reg} - V_b^{reg}\) (independe da referência de registro).

![Efeito da referência](../assets/figuras/efeito_referencia.svg){ .fig loading=lazy }
/// caption
**Figura 1.** A mesma fonte posterior (modelo direto) vista com três referências. Topografia, polaridade e amplitude aparentes mudam, mas a fonte é a mesma.
///

## Tipos de referência

| Referência | Definição | Vantagens | Desvantagens | Uso |
|---|---|---|---|---|
| **Vértex (Cz)** | Todos contra Cz | Simples; padrão de alguns sistemas (EGI) | Cz é ativo; zera Cz | Registro (re-referenciar depois) |
| **Orelhas ligadas / mastoides ligadas (A1+A2, M1+M2)** | Média de A1 e A2 (matemática, não física) | Tradição em ERP; simétrica | Mastoides captam temporal e ECG; ligar fisicamente cria curto que distorce | ERP (P300, N400), sono |
| **Orelha ipsilateral / contralateral** | Cada hemisfério contra sua orelha (ou a oposta) | Clássica em clínica | Contaminação temporal e por ECG | Clínica (montagem referencial) |
| **Nariz / ponta do nariz** | — | Útil para MMN (inversão nas mastoides) | Artefatos musculares | ERP auditivo |
| **Média comum (CAR)** | Subtrai a média de todos os canais | Aproxima referência "neutra" se houver **muitos canais bem distribuídos** (≥ 64) cobrindo a cabeça ([Dien, 1998](https://doi.org/10.3758/BF03209414)) | Com poucos canais ou cobertura parcial, é enviesada; espalha artefatos de um canal para todos | Padrão em pesquisa e fontes; **exigida para localização de fontes** (como projetor) |
| **REST** (*Reference Electrode Standardization Technique*) | Reconstrói a referência no "infinito" com um modelo direto | Teoricamente mais neutra ([Yao, 2001](https://doi.org/10.1088/0967-3334/22/4/305)) | Depende do modelo de cabeça | Pesquisa (`mne.set_eeg_reference('REST')`) |
| **Laplaciano de superfície / CSD** | 2ª derivada espacial (densidade de corrente) | **Independente de referência**; ↑ resolução espacial; ↓ condução de volume | Sensível a ruído e às bordas; exige boa densidade | Conectividade, localização de fonte radial ([Kayser & Tenke, 2015](https://doi.org/10.1016/j.ijpsycho.2015.04.012)) |
| **Bipolar** | Diferença entre vizinhos | Rejeita atividade comum ampla; destaca gradientes locais | Cancela campos amplos; atividade fica "entre" eletrodos | **Clínica**, epilepsia |

### Implementação no MNE

```python
raw.set_eeg_reference("average", projection=False)      # média comum
raw.set_eeg_reference(["TP9", "TP10"])                   # mastoides "ligadas" (média matemática)
raw.set_eeg_reference("REST", forward=fwd)               # REST (requer modelo direto)
raw_csd = mne.preprocessing.compute_current_source_density(raw)   # Laplaciano (CSD)
raw_bip = mne.set_bipolar_reference(raw, anode=["Fp1", "F7"], cathode=["F7", "T7"])
```

Detalhes e armadilhas em [Re-referenciamento](../06-preprocessamento/referenciamento.md).

## Localização: inversão de fase e amplitude máxima

### Montagem bipolar: inversão de fase

Convenção clínica: **entrada 1 negativa em relação à entrada 2 → deflexão para cima**. Numa cadeia bipolar (A–B, B–C, C–D), se o máximo de negatividade estiver em **C**:

- B–C: B é menos negativo que C, então a diferença é positiva e a deflexão vai **para baixo**.
- C–D: C é mais negativo que D, então a deflexão vai **para cima**.

A deflexão **inverte de direção** nos dois canais que compartilham o eletrodo C: **inversão de fase em C** = localização do máximo de negatividade.

```mermaid
flowchart LR
    A["A (−10 µV)"] --- B["B (−40 µV)"] --- C["C (−100 µV)<br/>MÁXIMO"] --- D["D (−40 µV)"] --- E["E (−10 µV)"]
```

| Canal | Diferença | Deflexão |
|---|---|---|
| A–B | −10 − (−40) = +30 | ↓ |
| B–C | −40 − (−100) = +60 | ↓ |
| C–D | −100 − (−40) = −60 | **↑** (inversão) |
| D–E | −40 − (−10) = −30 | ↑ |

**Armadilha da cadeia terminal**: se o máximo estiver no **fim** de uma cadeia (por exemplo, Fp1 ou O1), não há inversão. Confirme com montagem referencial.

### Montagem referencial: amplitude máxima

A maior deflexão indica o eletrodo mais próximo da fonte, **desde que a referência seja inativa**. Se a referência estiver no campo (por exemplo, orelha ipsilateral durante uma espícula temporal), surgem falsas inversões e deflexões em canais distantes.

## Montagens clínicas padrão (ACNS Guideline 3)

A ACNS recomenda um conjunto mínimo de montagens: **bipolar longitudinal**, **bipolar transversal** e **referencial** ([Acharya et al., 2016](https://doi.org/10.1097/WNP.0000000000000317)). Ordem de exibição: **anterior antes de posterior**, **esquerda antes de direita**.

=== "Bipolar longitudinal (LB, "dupla banana")"

    | # | Cadeia temporal esquerda | # | Cadeia parassagital esquerda |
    |---|---|---|---|
    | 1 | Fp1–F7 | 5 | Fp1–F3 |
    | 2 | F7–T7 | 6 | F3–C3 |
    | 3 | T7–P7 | 7 | C3–P3 |
    | 4 | P7–O1 | 8 | P3–O1 |

    | # | Linha média | # | Parassagital direita | # | Temporal direita |
    |---|---|---|---|---|---|
    | 9 | Fz–Cz | 11 | Fp2–F4 | 15 | Fp2–F8 |
    | 10 | Cz–Pz | 12 | F4–C4 | 16 | F8–T8 |
    | | | 13 | C4–P4 | 17 | T8–P8 |
    | | | 14 | P4–O2 | 18 | P8–O2 |

    Com o array IFCN, adiciona-se a cadeia temporal inferior: F9–T9, T9–P9 (e F10–T10, T10–P10).

=== "Bipolar transversal (TB)"

    | Linha | Canais |
    |---|---|
    | Frontopolar | Fp1–Fp2 (ou F7–Fp1, Fp1–Fp2, Fp2–F8) |
    | Frontal | F7–F3, F3–Fz, Fz–F4, F4–F8 |
    | Central | A1–T7, T7–C3, C3–Cz, Cz–C4, C4–T8, T8–A2 |
    | Parietal | P7–P3, P3–Pz, Pz–P4, P4–P8 |
    | Occipital | O1–O2 |

=== "Referencial (orelha ipsilateral)"

    Fp1–A1, F3–A1, C3–A1, P3–A1, O1–A1, F7–A1, T7–A1, P7–A1, Fz–A1/A2, Cz–A1/A2, Pz–A1/A2, Fp2–A2, F4–A2, C4–A2, P4–A2, O2–A2, F8–A2, T8–A2, P8–A2.

=== "Referencial (média)"

    Todos os eletrodos contra a média comum: Fp1–Avg, F3–Avg, … , O2–Avg. Útil quando as orelhas estão contaminadas (atividade temporal, ECG).

=== "Circunferencial ("halo")"

    Fp1–F7, F7–T7, T7–P7, P7–O1, O1–O2, O2–P8, P8–T8, T8–F8, F8–Fp2, Fp2–Fp1.

### Montagem para sono (AASM)

- **EEG**: F4–M1, C4–M1, O2–M1 (alternativas: F3–M2, C3–M2, O1–M2; também Fz–Cz, Cz–Oz, C4–M1 como alternativa aceitável).
- **EOG**: E1–M2 (1 cm abaixo do canto externo do olho esquerdo) e E2–M2 (1 cm acima do canto externo do olho direito).
- **EMG**: mento (3 eletrodos: 1 de reserva).
- **ECG**: derivação II modificada.

## Como escolher

| Objetivo | Montagem/referência sugerida |
|---|---|
| Leitura clínica geral | LB + TB + referencial (alternar) |
| Descarga temporal | LB com cadeia inferior (F9/T9/P9) + referencial em Cz ou média |
| Atividade generalizada (ex.: 3 Hz) | Referencial (bipolar pode "cancelar") |
| ERP | Média (≥ 32–64 canais) ou mastoides ligadas (seguir a literatura do componente) |
| Conectividade | Laplaciano/CSD ou espaço de fontes (reduz condução de volume) |
| Fontes | Média comum (projetor) |
| BCI de imagética motora | Laplaciano em C3/C4 ou CSP |

## Referências

1. Acharya JN, Hani AJ, Thirumala P, Tsuchida TN. American Clinical Neurophysiology Society Guideline 3: a proposal for standard montages to be used in clinical EEG. *J Clin Neurophysiol*. 2016;33(4):312–316. [doi:10.1097/WNP.0000000000000317](https://doi.org/10.1097/WNP.0000000000000317)
2. Dien J. Issues in the application of the average reference: review, critiques, and recommendations. *Behav Res Methods Instrum Comput*. 1998;30:34–43. [doi:10.3758/BF03209414](https://doi.org/10.3758/BF03209414)
3. Yao D. A method to standardize a reference of scalp EEG recordings to a point at infinity. *Physiol Meas*. 2001;22(4):693–711. [doi:10.1088/0967-3334/22/4/305](https://doi.org/10.1088/0967-3334/22/4/305)
4. Kayser J, Tenke CE. Issues and considerations for using the scalp surface Laplacian in EEG/ERP research: a tutorial review. *Int J Psychophysiol*. 2015;97(3):189–209. [doi:10.1016/j.ijpsycho.2015.04.012](https://doi.org/10.1016/j.ijpsycho.2015.04.012)
5. Perrin F, Pernier J, Bertrand O, Echallier JF. Spherical splines for scalp potential and current density mapping. *Electroencephalogr Clin Neurophysiol*. 1989;72(2):184–187. [doi:10.1016/0013-4694(89)90180-6](https://doi.org/10.1016/0013-4694(89)90180-6)
6. Nunez PL, Srinivasan R. *Electric Fields of the Brain*. 2nd ed. Oxford University Press; 2006 (cap. 7, "Recording strategies, reference issues"). ISBN 978-0-19-505038-7.
7. Berry RB, et al. *The AASM Manual for the Scoring of Sleep and Associated Events*. Version 3. American Academy of Sleep Medicine; 2023.
8. Yao D, Qin Y, Hu S, et al. Which reference should we use for EEG and ERP practice? *Brain Topogr*. 2019;32(4):530–549. [doi:10.1007/s10548-019-00707-x](https://doi.org/10.1007/s10548-019-00707-x)
