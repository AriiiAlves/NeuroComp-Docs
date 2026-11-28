# Re-referenciamento

!!! abstract "Resumo"
    Com dados digitais registrados contra uma referência comum, qualquer outra referência pode ser calculada depois. As opções e seus efeitos estão em [Montagens e referências](../02-aquisicao/montagens.md). Para pré-processamento: **(1)** marque canais ruins antes; **(2)** use **média comum** com cobertura ampla (≥ 32–64 canais) ou a referência padrão da literatura do seu componente; **(3)** lembre que a referência média **reduz o posto** (*rank*) dos dados em 1, o que importa para a ICA e para covariâncias; **(4)** para fontes, a referência média deve estar como **projetor**; **(5)** CSD/Laplaciano elimina a dependência da referência.

## Matemática

Dados \(\mathbf{X}\in\mathbb{R}^{M\times T}\) registrados contra uma referência. Re-referenciar é uma **transformação linear**:

\[
\mathbf{X}' = \mathbf{R}\,\mathbf{X},\qquad
\mathbf{R}_{avg} = \mathbf{I} - \tfrac{1}{M}\mathbf{1}\mathbf{1}^\top
\]

\(\mathbf{R}_{avg}\) tem posto \(M-1\): após a referência média, um canal é **combinação linear** dos outros (a soma é zero). Consequências:

- A ICA só consegue estimar \(M-1\) componentes (o MNE detecta isso com `rank="info"`/automático).
- Matrizes de covariância ficam singulares: use regularização (*shrinkage*).

## Prática

```python
import mne
arquivo = mne.datasets.eegbci.load_data(subjects=1, runs=[1], update_path=True)[0]
raw = mne.io.read_raw_edf(arquivo, preload=True)
mne.datasets.eegbci.standardize(raw)
raw.set_montage("standard_1005").filter(1.0, 40.0)

raw.info["bads"] = ["T10"]                                   # 1) canais ruins primeiro
raw_avg = raw.copy().set_eeg_reference("average")            # 2) média (ignora os 'bads')
print("Posto após a média:", mne.compute_rank(raw_avg, rank="info"))

raw_proj = raw.copy().set_eeg_reference("average", projection=True)   # como projetor (para fontes)
raw_lig = raw.copy().set_eeg_reference(["T9", "T10"])                 # "orelhas/mastoides" (aqui T9/T10)
raw_csd = mne.preprocessing.compute_current_source_density(raw.copy().interpolate_bads())  # CSD

# Recuperar a referência original como canal (ex.: registro feito contra Cz, sem o canal Cz no arquivo)
raw_cz = mne.add_reference_channels(raw.copy().drop_channels(["Cz"]), ref_channels=["Cz"])
raw_cz.set_montage("standard_1005")
raw_cz.set_eeg_reference("average")                          # agora Cz volta a ter sinal
```

!!! warning "Armadilhas"
    - **Canais ruins na média**: um canal com 200 µV de ruído contamina todos os outros com 200/M µV.
    - **Canais não EEG** (EOG, ECG) nunca entram na média (o MNE já faz isso pelo tipo de canal).
    - **REST** exige um modelo direto (`forward=`): `raw.set_eeg_reference("REST", forward=fwd)`.
    - **BioSemi**: dados sem referência efetiva (CMS/DRL). Re-referencie sempre.
    - **Comparabilidade**: ERPs com referências diferentes não são diretamente comparáveis em amplitude e topografia.

## Referências

1. Dien J. Issues in the application of the average reference: review, critiques, and recommendations. *Behav Res Methods Instrum Comput*. 1998;30:34–43. [doi:10.3758/BF03209414](https://doi.org/10.3758/BF03209414)
2. Yao D. A method to standardize a reference of scalp EEG recordings to a point at infinity. *Physiol Meas*. 2001;22(4):693–711. [doi:10.1088/0967-3334/22/4/305](https://doi.org/10.1088/0967-3334/22/4/305)
3. Yao D, Qin Y, Hu S, et al. Which reference should we use for EEG and ERP practice? *Brain Topogr*. 2019;32(4):530–549. [doi:10.1007/s10548-019-00707-x](https://doi.org/10.1007/s10548-019-00707-x)
4. Kayser J, Tenke CE. Issues and considerations for using the scalp surface Laplacian in EEG/ERP research: a tutorial review. *Int J Psychophysiol*. 2015;97(3):189–209. [doi:10.1016/j.ijpsycho.2015.04.012](https://doi.org/10.1016/j.ijpsycho.2015.04.012)
5. MNE-Python. *Setting the EEG reference*. [mne.tools/stable/auto_tutorials/preprocessing/55_setting_eeg_reference.html](https://mne.tools/stable/auto_tutorials/preprocessing/55_setting_eeg_reference.html)
