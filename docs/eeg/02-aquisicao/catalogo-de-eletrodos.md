# Catálogo de sistemas de eletrodos

!!! abstract "Resumo"
    Esta página lista **as configurações de eletrodos (montagens de posição) disponíveis no MNE-Python**, que cobrem os principais padrões e fabricantes: **10-20, 10-10 e 10-5**, **BioSemi** (16–256), **EGI/Magstim Geodesic Sensor Net / HydroCel** (32–257), **EasyCap**, **Brain Products** e toucas institucionais. Para cada uma: número de eletrodos, descrição, mapa de posições e **nomes de todos os canais**. As tabelas são **geradas automaticamente** a partir da biblioteca (`scripts/gerar_tabelas.py`), então refletem exatamente o que o código aceita.

## Como usar uma montagem

```python
import mne

# Lista todas as montagens embutidas (com descrição)
for nome, desc in mne.channels.get_builtin_montages(descriptions=True):
    print(nome, "-", desc)

montage = mne.channels.make_standard_montage("standard_1020")
print(montage.ch_names)            # nomes dos canais
montage.plot(show_names=True)       # mapa 2D

raw.set_montage(montage, on_missing="warn")   # associa posições aos canais do Raw
# Montagem a partir de arquivo próprio (.elc, .sfp, .bvef, .loc, .csd, BIDS electrodes.tsv…)
montage = mne.channels.read_custom_montage("minha_touca.elc")
```

!!! tip "Seus canais não batem com a montagem?"
    1. **Maiúsculas/minúsculas**: `raw.set_montage(..., match_case=False)`.
    2. **Prefixos/sufixos** de exportação (`EEG Fp1-REF`, `Fp1-LE`): renomeie com `raw.rename_channels(lambda n: n.replace("EEG ", "").replace("-REF", ""))`.
    3. **Nomenclatura antiga**: T3→T7, T4→T8, T5→P7, T6→P8.
    4. **Canais não EEG** (ECG, EOG, EMG): defina o tipo com `raw.set_channel_types({...})` antes da montagem.
    5. Use `on_missing="warn"` para continuar com canais sem posição.

## Resumo de todas as montagens

--8<-- "eeg/_gerado/montagens_resumo.md"

## Diferenças entre famílias de nomenclatura

| Família | Exemplo de nomes | Lógica |
|---|---|---|
| **10-20/10-10/10-5** (`standard_*`, `fsaverage_*`, `spherical_*`) | Fp1, AF3, FC5, FCC3h, CPP1h | Região + número (ímpar = esq.) |
| **BioSemi** (`biosemi*`) | A1…A32, B1…B32… (128+); ou nomes 10-20 para 16/32/64 | Blocos de 32 eletrodos por letra (A–H) em toucas ≥ 128 |
| **EGI HydroCel** (`GSN-HydroCel-*`) | E1…E256, **Cz** como referência de vértex | Numeração sequencial do fabricante; **129/257 incluem a referência Cz** |
| **EasyCap numerados** (`easycap-M10`, `M43`) | 1…61 / 1…64 | Arranjos equidistantes |
| **Colin27 variantes** | alfabético (A1, B2), *postfixed* (Fp1', C3''), *prefixed*, *primed* | Convenções alternativas para posições intermediárias |

!!! note "Correspondência aproximada 10-20 ↔ HydroCel"
    Em redes EGI, alguns sensores ficam próximos de posições 10-20 (por exemplo, nas redes de 128/129: E11 ≈ Fz, E36 ≈ C3, E104 ≈ C4, E62 ≈ Pz, E70 ≈ O1, E83 ≈ O2, E22 ≈ Fp1, E9 ≈ Fp2). A correspondência é **aproximada** e varia com o tamanho da rede e a cabeça. Use as posições digitalizadas/do modelo sempre que possível.

## Catálogo completo

--8<-- "eeg/_gerado/montagens.md"

## Outros sistemas não incluídos no MNE

| Sistema | Observação | Como obter posições |
|---|---|---|
| **ANT Neuro waveguard** (32–256) | Nomes 10-5 | Arquivos `.elc` do fabricante; `read_custom_montage` |
| **Brain Products actiCAP / R-Net** (32–128) | Nomes 10-10; arquivos **`.bvef`** | `read_custom_montage("CACS-64.bvef")` |
| **g.tec g.SCARABEO / g.SAHARA** | Nomes 10-10 | Fabricante |
| **Neuroscan Quik-Cap** | Nomes 10-10 | `.sfp`/`.asc` do fabricante |
| **Emotiv EPOC (14)** | AF3, F7, F3, FC5, T7, P7, O1, O2, P8, T8, FC6, F4, F8, AF4 | Subconjunto de `standard_1020` |
| **Muse (4)** | TP9, AF7, AF8, TP10 | Subconjunto de `standard_1005` |
| **OpenBCI Cyton (8/16)** | Configurável (ex.: Fp1, Fp2, C3, C4, P7, P8, O1, O2) | Subconjunto de `standard_1020` |
| **Neuroelectrics Enobio (8–32)** | Nomes 10-10 | Subconjunto de `standard_1005` |
| **cEEGrid / ear-EEG** | Nomes próprios (L1–L10, R1–R10) | Montagem customizada |
| **Montagem de UTI reduzida** | Fp1, Fp2, T7, T8, C3, C4, O1, O2 (+Cz) | Subconjunto de `standard_1020` |

Para criar uma montagem com subconjunto de canais:

```python
nomes = ["TP9", "AF7", "AF8", "TP10"]                      # ex.: Muse
info = mne.create_info(nomes, sfreq=256, ch_types="eeg")
info.set_montage("standard_1005")
mne.viz.plot_sensors(info, show_names=True)
```

## Referências

1. Gramfort A, Luessi M, Larson E, et al. MEG and EEG data analysis with MNE-Python. *Front Neurosci*. 2013;7:267. [doi:10.3389/fnins.2013.00267](https://doi.org/10.3389/fnins.2013.00267)
2. MNE-Python. *mne.channels.make_standard_montage* (documentação). [mne.tools](https://mne.tools/stable/generated/mne.channels.make_standard_montage.html)
3. Oostenveld R, Praamstra P. The five percent electrode system for high-resolution EEG and ERP measurements. *Clin Neurophysiol*. 2001;112(4):713–719. [doi:10.1016/S1388-2457(00)00527-7](https://doi.org/10.1016/S1388-2457(00)00527-7)
4. Tucker DM. Spatial sampling of head electrical fields: the geodesic sensor net. *Electroencephalogr Clin Neurophysiol*. 1993;87(3):154–163. [doi:10.1016/0013-4694(93)90121-B](https://doi.org/10.1016/0013-4694(93)90121-B)
5. Acharya JN, Hani AJ, Cheek J, Thirumala P, Tsuchida TN. American Clinical Neurophysiology Society Guideline 2: guidelines for standard electrode position nomenclature. *J Clin Neurophysiol*. 2016;33(4):308–311. [doi:10.1097/WNP.0000000000000316](https://doi.org/10.1097/WNP.0000000000000316)
6. BioSemi. *Headcaps and electrode positions*. [biosemi.com/headcap.htm](https://www.biosemi.com/headcap.htm)
7. Holmes CJ, Hoge R, Collins L, et al. Enhancement of MR images using registration for signal averaging. *J Comput Assist Tomogr*. 1998;22(2):324–333 (modelo Colin27). [doi:10.1097/00004728-199803000-00032](https://doi.org/10.1097/00004728-199803000-00032)
