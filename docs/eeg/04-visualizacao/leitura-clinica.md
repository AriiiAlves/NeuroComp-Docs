# Leitura visual clínica do EEG

!!! abstract "Resumo"
    A leitura clínica é **sistemática**: confirme os **parâmetros técnicos** (sensibilidade, velocidade, filtros, montagem), avalie o **ritmo de fundo** (frequência, amplitude, simetria, reatividade, continuidade, gradiente anteroposterior), procure **anormalidades** (lentificação focal/difusa, descargas epileptiformes, padrões periódicos), analise **sono e ativações**, **identifique artefatos** e conclua com **impressão e correlação clínica**. Um achado só é real se tiver **campo fisiológico** e se confirmar em **mais de uma montagem**.

## Parâmetros de exibição

| Parâmetro | Padrão | Quando mudar |
|---|---|---|
| **Sensibilidade** | 7 µV/mm (adulto) | 10–15 µV/mm em crianças ou com alta amplitude; 2 µV/mm em suspeita de inatividade |
| **Velocidade (timebase)** | 30 mm/s ≈ **10 s por tela** | 15 mm/s (20 s/tela) para ritmos lentos e sono; 60 mm/s (5 s) para morfologia de espículas |
| **Passa-alta (LFF)** | 0,5–1 Hz | 0,1–0,3 Hz para ver delta lento/DC; 1–2 Hz para reduzir suor (com cautela) |
| **Passa-baixa (HFF)** | 70 Hz | 35–40 Hz para reduzir EMG (**pode criar falsas "espículas" a partir de EMG**) |
| **Notch** | desligado | Ligar se o 50/60 Hz impedir a leitura (verificar a causa técnica antes) |

No MNE: `raw.plot(duration=10, scalings=dict(eeg=35e-6), highpass=0.5, lowpass=70)`. Com 10 canais por "altura" típica de tela, `scalings` ≈ 35–50 µV reproduz bem a sensação de 7 µV/mm.

## Roteiro sistemático de leitura

```mermaid
flowchart TD
    A["1. Dados técnicos<br/>idade, estado, medicação, montagem,<br/>impedâncias, ECG, anotações do técnico"] --> B["2. Ritmo de fundo em vigília<br/>PDR: frequência, amplitude, simetria,<br/>reatividade, gradiente AP"]
    B --> C["3. Atividade não dominante<br/>beta, teta, μ, lambda"]
    C --> D["4. Anormalidades de fundo<br/>lentificação difusa / focal,<br/>assimetrias, descontinuidade"]
    D --> E["5. Transientes<br/>epileptiformes? variantes benignas?<br/>artefatos?"]
    E --> F["6. Ativações<br/>HV, ELI, abertura ocular"]
    F --> G["7. Sono<br/>vértex, fusos, complexos K,<br/>simetria, ativação de descargas"]
    G --> H["8. Padrões periódicos/rítmicos<br/>(terminologia ACNS, se UTI)"]
    H --> I["9. Impressão + correlação clínica"]
```

### Perguntas-chave por etapa

**Ritmo de fundo (vigília)**

- O ritmo dominante posterior tem **≥ 8 Hz** (adulto)? É **reativo** à abertura ocular?
- Há **gradiente anteroposterior** (rápido e baixo à frente, alfa atrás)?
- **Simetria**: amplitude com diferença < 50 % e frequência com diferença < 1 Hz entre hemisférios?
- **Continuidade**: há períodos de supressão?

**Lentificação**

- **Focal** (um eletrodo ou região) × **difusa**? **Intermitente** × **contínua**? **Rítmica** (FIRDA, TIRDA) × **polimórfica**?
- A lentificação focal contínua e polimórfica sugere lesão estrutural.

**Transientes agudos**

- Duração (espícula < 70 ms; onda aguda 70–200 ms), **onda lenta após**, **perturbação do fundo**, **campo** (vários eletrodos com gradiente).
- Aplique os **critérios IFCN** (≥ 4/6; ver [Variantes normais](../01-neurociencia/variantes-normais.md)).
- Confirme em **montagem bipolar** (inversão de fase) **e referencial** (amplitude máxima).

**Artefato ou cérebro?**

| Pista de artefato | Pista de origem cerebral |
|---|---|
| Restrito a **um único eletrodo** sem campo | Campo com decaimento gradual nos vizinhos |
| Periodicidade exata (ECG, equipamentos) | Variabilidade fisiológica |
| Morfologia não fisiológica (degraus, saturação) | Morfologia compatível (espícula + onda lenta) |
| Coincide com EOG, EMG, ECG, vídeo | Independe de canais auxiliares |
| Muda com reposicionamento do eletrodo | Persiste |

## Leitura assistida por quantificação (qEEG)

Ferramentas quantitativas complementam, mas **não substituem**, a leitura visual:

- **Espectrograma comprimido (CSA/DSA)**: horas de EEG numa tela. Detecta crises (aumento de potência), assimetrias e ciclos de sono. Muito usado em UTI.
- **aEEG**: amplitude integrada (neonatal).
- **Índices**: razão alfa/delta, BSI (simetria), supressão (%), ritmicidade.
- **Detecção automática de espículas e crises**: sensibilidade alta, especificidade variável. Sempre **revise visualmente**.

```python
# Espectrograma de longa duração (estilo CSA) com MNE
import numpy as np, matplotlib.pyplot as plt
picks = ["F3", "C3", "P3", "O1"]
x = raw.get_data(picks=picks).mean(0)
from scipy.signal import spectrogram
f, t, S = spectrogram(x, fs=raw.info["sfreq"], nperseg=int(4 * raw.info["sfreq"]), noverlap=0)
plt.pcolormesh(t / 60, f, 10 * np.log10(S), shading="auto", cmap="magma")
plt.ylim(0, 30); plt.xlabel("min"); plt.ylabel("Hz"); plt.colorbar(label="dB")
```

## Erros mais comuns de interpretação

1. **Superinterpretar** variantes benignas e transientes da sonolência como epileptiformes ([Benbadis & Lin, 2008](https://doi.org/10.1159/000115641)).
2. Interpretar **artefatos** (ECG, EMG filtrado, eletrodo) como atividade cerebral.
3. Ignorar o **estado** (sonolência × vigília) e a **idade**.
4. Ignorar **fármacos** (beta difuso por benzodiazepínicos).
5. Concluir com base numa **única montagem**.
6. Usar **filtros agressivos** de exibição sem perceber.

## Referências

1. Kane N, Acharya J, Beniczky S, et al. A revised glossary of terms most commonly used by clinical electroencephalographers and updated proposal for the report format of the EEG findings. Revision 2017. *Clin Neurophysiol Pract*. 2017;2:170–185. [doi:10.1016/j.cnp.2017.07.002](https://doi.org/10.1016/j.cnp.2017.07.002)
2. Tatum WO 4th, et al. American Clinical Neurophysiology Society Guideline 7: guidelines for EEG reporting. *J Clin Neurophysiol*. 2016;33(4):328–332. [doi:10.1097/WNP.0000000000000319](https://doi.org/10.1097/WNP.0000000000000319)
3. Benbadis SR, Lin K. Errors in EEG interpretation and misdiagnosis of epilepsy. *Eur Neurol*. 2008;59:267–271. [doi:10.1159/000115641](https://doi.org/10.1159/000115641)
4. Tatum WO (ed). *Handbook of EEG Interpretation*. 3rd ed. Springer Publishing; 2021.
5. Kural MA, Duez L, Sejer Hansen V, et al. Criteria for defining interictal epileptiform discharges in EEG: a clinical validation study. *Neurology*. 2020;94(20):e2139–e2147. [doi:10.1212/WNL.0000000000009439](https://doi.org/10.1212/WNL.0000000000009439)
6. Hirsch LJ, Fong MWK, Leitinger M, et al. American Clinical Neurophysiology Society's Standardized Critical Care EEG Terminology: 2021 Version. *J Clin Neurophysiol*. 2021;38(1):1–29. [doi:10.1097/WNP.0000000000000806](https://doi.org/10.1097/WNP.0000000000000806)
7. Libenson MH. *Practical Approach to Electroencephalography*. Elsevier.
