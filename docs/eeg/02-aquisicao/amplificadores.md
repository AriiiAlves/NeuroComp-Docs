# Amplificadores e digitalização

!!! abstract "Resumo"
    O EEG é medido por **amplificadores diferenciais** (de instrumentação) que amplificam a diferença entre duas entradas e **rejeitam** o que é comum a ambas: a interferência de 50/60 Hz acoplada ao corpo inteiro. A qualidade depende de **CMRR** (> 100 dB), **impedância de entrada** (> 1 GΩ), **ruído de entrada** (< 1 µV RMS) e de circuitos que reduzem a tensão de modo comum (**DRL**, **CMS/DRL**). Depois, o sinal é **filtrado** (anti-aliasing) e **digitalizado** por um ADC (tipicamente sigma-delta de 24 bits) a uma taxa \(f_s\) que deve respeitar **Nyquist** (\(f_s > 2 f_{max}\)).

## O amplificador diferencial

\[
V_{out} = G_d\,(V_+ - V_-) + G_c\,\frac{V_+ + V_-}{2}
\]

- \(G_d\): ganho diferencial (desejado). \(G_c\): ganho de modo comum (indesejado).
- **CMRR** (*common-mode rejection ratio*):

\[
\text{CMRR} = \frac{G_d}{G_c},\qquad \text{CMRR}_{dB} = 20\log_{10}\frac{G_d}{G_c}
\]

![CMRR](../assets/figuras/cmrr.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Um sinal de 10 Hz (20 µV) somado a 20 mV de modo comum a 60 Hz. Com CMRR de 60 dB a saída é dominada por 60 Hz; com 110 dB o EEG reaparece.
///

### Amplificador de instrumentação

Topologia de 3 amplificadores operacionais: dois *buffers* de entrada de alta impedância e um estágio diferencial. Características: \(Z_{in}\) altíssima (GΩ–TΩ), CMRR > 100–120 dB e ganho ajustável por um único resistor. Exemplos de CIs usados em EEG: INA128/INA333, AD620, e *front-ends* integrados como **ADS1299** (TI; 8 canais, 24 bits, ganho programável, usado no OpenBCI).

### CMRR efetivo e desbalanço de impedância

Mesmo com um amplificador perfeito, **impedâncias de eletrodo diferentes** (\(Z_1 \neq Z_2\)) e a impedância de modo comum de entrada \(Z_{cm}\) formam divisores desiguais que convertem modo comum em diferencial:

\[
V_{diff,erro} \approx V_{cm}\,\frac{\Delta Z}{Z_{cm}}
\quad\Rightarrow\quad
\text{CMRR}_{efetivo} \approx \frac{Z_{cm}}{\Delta Z}
\]

**Exemplo:** \(V_{cm}\) = 10 mV, \(\Delta Z\) = 10 kΩ, \(Z_{cm}\) = 100 MΩ → erro de **1 µV**. Com \(Z_{cm}\) = 10 GΩ → 0,01 µV. Daí as duas regras: **impedância de entrada alta** e **impedâncias de eletrodo equilibradas** ([Metting van Rijn et al., 1990](https://doi.org/10.1007/BF02441961)).

## Reduzindo o modo comum: terra, DRL e CMS/DRL

| Técnica | Como funciona | Exemplo |
|---|---|---|
| **Eletrodo "terra" (ground)** passivo | Conecta o corpo ao comum do amplificador isolado, limitando o \(V_{cm}\) | AFz, Fpz, testa ou punho em sistemas clínicos |
| **DRL** (*driven right leg*) | Mede o \(V_{cm}\), inverte e amplifica, e injeta pela "terra": realimentação negativa ativa que reduz o \(V_{cm}\) em 20–40 dB | ECG, EEG; ADS1299 (*bias drive*) ([Winter & Webster, 1983](https://doi.org/10.1109/TBME.1983.325168)) |
| **CMS/DRL** (BioSemi) | **CMS** (*Common Mode Sense*) é o eletrodo de referência ativo do laço; **DRL** força o potencial do corpo a seguir a referência. **Não há referência fixa no registro**: os dados são gravados "contra CMS", com ~40 dB de CMRR extra, e a re-referência offline é **obrigatória** | BioSemi ActiveTwo |
| **Isolamento galvânico** | Amplificador alimentado por bateria/isolado: o \(V_{cm}\) em relação à rede fica pequeno e flutuante | Todos os equipamentos médicos |
| **Blindagem ativa** (*active shielding*) | A malha do cabo é acionada com o próprio sinal (*guarding*), anulando a capacitância cabo-blindagem | Sistemas de alta impedância |

!!! warning "BioSemi: re-referencie sempre"
    Dados BioSemi (.bdf) vêm sem referência efetiva. Analisar os canais "como estão" deixa **~40 dB a menos de CMRR** e muito ruído de 50/60 Hz. Re-referencie (média, mastoides) antes de qualquer análise.

## Referência e terra: não confunda

- **Referência**: a entrada (–) contra a qual cada canal é medido (em sistemas referenciais, a mesma para todos). Define **o que o canal significa**.
- **Terra (ground/bias)**: apenas fixa o potencial do corpo ao comum do circuito. **Não** participa da diferença medida.

Veja [Montagens e referências](montagens.md).

## Acoplamento AC × DC

| Modo | Implementação | Vantagens | Desvantagens |
|---|---|---|---|
| **AC** | Capacitor de acoplamento ou passa-alta analógico (0,01–0,5 Hz) antes do ganho | Elimina offset de eletrodo (até ±300 mV), permite ganho alto | Perde sinais lentos e distorce DC; recupera-se lentamente após saturação |
| **DC** | Sem passa-alta; ADC de grande faixa dinâmica (24 bits, ±300–400 mV) | Registra potenciais lentos (DC shifts, infra-lentos, CNV) | Exige Ag/AgCl estável; deriva |

Sistemas modernos de pesquisa (BioSemi, actiCHamp, g.tec) são frequentemente **DC-acoplados com ADCs de 24 bits**. O passa-alta é aplicado depois, em software, com mais controle.

## Ruído de entrada

O ruído próprio do amplificador (referido à entrada) é especificado em uma banda:

| Equipamento (classe) | Ruído de entrada típico |
|---|---|
| Pesquisa de alto nível | 0,3–0,6 µV RMS (0,1–100 Hz) |
| Clínico | 1–2 µV pico a pico |
| Consumo/wearable | 1–5 µV RMS |

O ruído total no canal é a soma quadrática: ruído do amplificador + ruído térmico do eletrodo + ruído eletroquímico da interface. Veja [Teoria do ruído](teoria-do-ruido.md).

## Digitalização

### Teorema da amostragem (Nyquist-Shannon)

Um sinal com banda limitada a \(f_{max}\) é reconstruído perfeitamente se amostrado a

\[
f_s > 2\,f_{max}
\]

\(f_N = f_s/2\) é a **frequência de Nyquist**. Componentes acima de \(f_N\) **dobram** (*aliasing*) para frequências mais baixas: \(f_{alias} = |f - k f_s|\). Por isso há sempre um **filtro anti-aliasing analógico** antes do ADC e, em ADCs sigma-delta, um filtro digital de decimação.

![Amostragem](../assets/figuras/amostragem_quantizacao.svg){ .fig loading=lazy }
/// caption
**Figura 2.** Esquerda: um sinal de 9 Hz amostrado a 10 Hz aparece como 1 Hz (aliasing). Centro: quantização com 3 bits. Direita: resolução (µV por LSB) em função do número de bits para faixas de entrada típicas.
///

!!! tip "Regra prática para a taxa de amostragem"
    - Use \(f_s\) ≥ **3–4×** a maior frequência de interesse (filtros anti-aliasing reais não são verticais). Para EEG até 100 Hz: 500 Hz é seguro.
    - Para ERPs precoces e análise de latência precisa: 1000 Hz.
    - Reamostrar (*downsample*) depois é fácil e sem perda se feito corretamente. Recuperar banda não registrada é impossível. Veja [Reamostragem](../06-preprocessamento/reamostragem.md).

### Quantização e faixa dinâmica

Com \(N\) bits e faixa de entrada \(\pm V_{ref}\):

\[
\text{LSB} = \frac{2V_{ref}}{2^N},\qquad
\text{SNR}_{quant,ideal} \approx 6{,}02\,N + 1{,}76\ \text{dB}
\]

| Bits | Faixa ±V | LSB (resolução) | Comentário |
|---|---|---|---|
| 12 | ±1 mV (após ganho) | 0,49 µV | Equipamentos antigos: exigem ganho alto e passa-alta AC |
| 16 | ±3,2 mV | 0,1 µV | Clínicos comuns |
| 24 | ±375 mV (sem ganho, DC) | 0,045 µV | ADS1299/BioSemi; DC-acoplado, sem saturação por offset |
| 24 (efetivos ~21–22) | — | — | Bits efetivos (ENOB) são menores que os nominais por causa do ruído |

**Arquivos:** EDF armazena amostras em 16 bits, com escala física por canal (ver [Formatos](../03-dados/formatos.md)). Se a faixa física declarada for grande demais, **perde-se resolução** na conversão para EDF. BDF usa 24 bits.

### Amostragem simultânea × multiplexada

ADCs **por canal** (simultâneos) evitam defasagem entre canais. ADCs **multiplexados** amostram canais em sequência, introduzindo pequenos atrasos (µs) que importam para conectividade de fase em altas frequências. Equipamentos modernos são simultâneos.

### Tipos de ADC

| Tipo | Princípio | Resolução | Uso |
|---|---|---|---|
| **Sigma-delta (ΣΔ)** | Sobreamostragem + modulação de ruído + decimação | 24 bits | **Padrão em EEG moderno** |
| SAR (aproximações sucessivas) | Busca binária | 12–18 bits | Sistemas antigos/clínicos |

## Especificações a verificar num amplificador

- [ ] CMRR (dB) **na frequência de rede**, com desbalanço de impedância especificado
- [ ] Impedância de entrada (diferencial e de modo comum)
- [ ] Ruído de entrada (µV RMS ou p-p, banda especificada)
- [ ] Resolução (bits) e **faixa de entrada** (±mV); acoplamento DC ou AC
- [ ] Taxas de amostragem disponíveis e filtro anti-aliasing (frequência de corte, ordem)
- [ ] Amostragem simultânea entre canais
- [ ] Canais auxiliares (EOG, ECG, EMG, respiração, GSR), bipolares, entradas de trigger
- [ ] Medição de impedância integrada
- [ ] Classificação de segurança (IEC 60601, tipo BF/CF), proteção contra desfibrilação (UTI)
- [ ] Compatibilidade: LSL, SDK, formatos de saída (EDF/BDF/BrainVision)

## Referências

1. Metting van Rijn AC, Peper A, Grimbergen CA. High-quality recording of bioelectric events. Part 1: Interference reduction, theory and practice. *Med Biol Eng Comput*. 1990;28:389–397. [doi:10.1007/BF02441961](https://doi.org/10.1007/BF02441961)
2. Winter BB, Webster JG. Driven-right-leg circuit design. *IEEE Trans Biomed Eng*. 1983;BME-30(1):62–66. [doi:10.1109/TBME.1983.325168](https://doi.org/10.1109/TBME.1983.325168)
3. Spinelli EM, Pallàs-Areny R, Mayosky MA. AC-coupled front-end for biopotential measurements. *IEEE Trans Biomed Eng*. 2003;50(3):391–395. [doi:10.1109/TBME.2003.808826](https://doi.org/10.1109/TBME.2003.808826)
4. Shannon CE. Communication in the presence of noise. *Proc IRE*. 1949;37(1):10–21. [doi:10.1109/JRPROC.1949.232969](https://doi.org/10.1109/JRPROC.1949.232969)
5. Usakli AB. Improvement of EEG signal acquisition: an electrical aspect for state of the art of front end. *Comput Intell Neurosci*. 2010;2010:630649. [doi:10.1155/2010/630649](https://doi.org/10.1155/2010/630649)
6. Webster JG (ed). *Medical Instrumentation: Application and Design*. 4th ed. Wiley; 2010 (cap. 6, "Biopotential amplifiers"). ISBN 978-0-471-67600-3.
7. Texas Instruments. *ADS1299: Low-noise, 8-channel, 24-bit analog-to-digital converter for EEG and biopotential measurements* (datasheet). [ti.com/product/ADS1299](https://www.ti.com/product/ADS1299)
8. BioSemi. *ActiveTwo: CMS/DRL* (documentação técnica). [biosemi.com/faq/cms&drl.htm](https://www.biosemi.com/faq/cms&drl.htm)
9. Sinha SR, Sullivan L, Sabau D, et al. American Clinical Neurophysiology Society Guideline 1: minimum technical requirements for performing clinical electroencephalography. *J Clin Neurophysiol*. 2016;33(4):303–307. [doi:10.1097/WNP.0000000000000308](https://doi.org/10.1097/WNP.0000000000000308)
