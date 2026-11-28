# Galeria de gráficos do MNE

!!! abstract "Resumo"
    Referência visual dos gráficos mais usados do MNE-Python, cada um com **o código que o gera** e uma figura feita com **dados reais** (PhysioNet EEGBCI; figuras geradas por `scripts/gerar_figuras_mne.py`). Os métodos seguem o padrão `objeto.plot_*()` e aceitam `axes=` para compor figuras próprias com matplotlib.

## Mapa dos métodos de plotagem

| Objeto | Método | O que mostra |
|---|---|---|
| `Raw` | `plot()` | Navegador do sinal contínuo |
| `Raw` | `plot_sensors()` / `mne.viz.plot_sensors(info)` | Posições dos eletrodos (2D/3D) |
| `Raw`/`Epochs` | `compute_psd().plot()` | Espectro de potência por canal |
| `Spectrum` | `plot_topomap(bands=...)` | Topografia de potência por banda |
| `Epochs` | `plot()` | Navegador de epochs |
| `Epochs` | `plot_image()` | Mapa ensaio × tempo (+ ERP médio) |
| `Epochs` | `plot_drop_log()` | Motivos de rejeição |
| `Evoked` | `plot()` | Curvas de todos os canais (*butterfly*) |
| `Evoked` | `plot_topomap(times=...)` | Topografias em instantes |
| `Evoked` | `plot_joint()` | *Butterfly* + topografias nos picos |
| `Evoked` | `plot_topo()` | Curva de cada canal na posição do sensor |
| `Evoked` | `animate_topomap()` | Animação da topografia |
| múltiplos `Evoked` | `mne.viz.plot_compare_evokeds()` | Condições sobrepostas com IC |
| `AverageTFR` | `plot()`, `plot_topo()`, `plot_joint()`, `plot_topomap()` | Tempo-frequência |
| `ICA` | `plot_components()`, `plot_sources()`, `plot_properties()`, `plot_overlay()` | Componentes independentes |
| `SourceEstimate` | `plot()` | Atividade no córtex 3D (PyVista) |
| — | `mne.viz.plot_alignment()` | Corregistro eletrodos-cabeça-MRI (3D) |
| — | `mne.Report` | Relatório HTML com tudo acima |

## Sensores

```python
mne.viz.plot_sensors(raw.info, show_names=True)          # 2D
raw.plot_sensors(kind="3d")                               # 3D interativo
```

![Sensores](../assets/figuras/mne/sensores.svg){ .fig loading=lazy width="440" }

## Espectro de potência (PSD)

```python
spectrum = raw.compute_psd(method="welch", fmin=1, fmax=40, n_fft=512)
spectrum.plot(average=False, amplitude=False)          # um traço por canal (dB)
spectrum.plot_topomap(bands={"Alfa (8-13 Hz)": (8, 13)}, normalize=True)
```

![PSD por canal](../assets/figuras/mne/psd_canais.svg){ .fig loading=lazy }

![PSD olhos abertos × fechados](../assets/figuras/mne/psd_oa_of.svg){ .fig loading=lazy }
/// caption
**Figura.** Bloqueio alfa em dados reais: o pico em ~10 Hz nos canais occipitais aparece com olhos fechados e some com olhos abertos (reatividade normal).
///

![Topomapas de bandas](../assets/figuras/mne/topomap_bandas.svg){ .fig loading=lazy }
/// caption
**Figura.** Potência relativa por banda (olhos fechados). O alfa tem máximo posterior, como esperado.
///

## Epochs: imagem ensaio × tempo

```python
epochs["maos"].plot_image(picks=["C3"], sigma=1.0)   # sigma suaviza entre ensaios
```

![Epochs image](../assets/figuras/mne/epochs_image.svg){ .fig loading=lazy width="520" }

## ERP: `plot_joint` e `plot_compare_evokeds`

```python
evoked = epochs.average()
evoked.plot_joint(times=[0.15, 0.35, 0.6])                # butterfly + topografias
mne.viz.plot_compare_evokeds({"esquerda": ep_esq.average(), "direita": ep_dir.average()},
                             picks="Cz", ci=0.95)
```

![Evoked joint](../assets/figuras/mne/evoked_joint.svg){ .fig loading=lazy }

![Compare evokeds](../assets/figuras/mne/compare_evokeds.svg){ .fig loading=lazy width="520" }

!!! tip "`plot_compare_evokeds` com listas"
    Passe **listas** de Evoked por condição (um por sujeito) para obter **intervalos de confiança entre sujeitos**: `{"A": [evk_s1, evk_s2, ...], "B": [...]}`.

## Tempo-frequência

```python
freqs = np.arange(6, 36, 1.0)
tfr = epochs.compute_tfr("morlet", freqs=freqs, n_cycles=freqs / 2, average=True)
tfr.apply_baseline((-1.0, -0.1), mode="percent")
tfr.plot(picks=["C3"], cmap="RdBu_r")
tfr.plot_topomap(tmin=0.5, tmax=2.5, fmin=8, fmax=13)     # ERD alfa/μ no escalpo
```

![TFR](../assets/figuras/mne/tfr_mi.svg){ .fig loading=lazy }
/// caption
**Figura.** Dessincronização (azul) μ/beta em C3 e C4 durante imagética motora das mãos (7 sujeitos, PhysioNet EEGBCI).
///

## ICA

```python
ica.plot_components()                 # topografias de todos os componentes
ica.plot_properties(raw, picks=[0])   # topografia + espectro + imagem por epoch + variância
ica.plot_sources(raw)                 # séries temporais
ica.plot_overlay(raw, exclude=[0])    # antes × depois da remoção
```

Veja [ICA](../06-preprocessamento/ica.md).

## 3D: alinhamento e fontes

```python
mne.viz.plot_alignment(raw.info, trans="fsaverage", subject="fsaverage",
                       subjects_dir=subjects_dir, surfaces=["head", "brain"], eeg=["original", "projected"])
stc.plot(subject="fsaverage", subjects_dir=subjects_dir, hemi="both", initial_time=0.1)
```

Requer `pyvista`/`pyvistaqt` (`pip install "mne[full]"`). Veja [Localização de fontes](../05-analise/trilha/09-fontes.md).

## Relatório HTML automático (`mne.Report`)

```python
report = mne.Report(title="Sujeito 01: controle de qualidade")
report.add_raw(raw, title="Raw", psd=True)
report.add_events(events, sfreq=raw.info["sfreq"], title="Eventos")
report.add_epochs(epochs, title="Epochs")
report.add_evokeds(evokeds)
report.add_ica(ica, title="ICA", inst=raw)
report.save("relatorio_sub-01.html", overwrite=True, open_browser=False)
```

O relatório é ideal para **controle de qualidade** sistemático em estudos com muitos sujeitos e é gerado automaticamente pelo MNE-BIDS-Pipeline.

## Dicas de estilo para publicação

- Use `fig, ax = plt.subplots(...)` e passe `axes=ax` para compor painéis.
- Exporte em **SVG/PDF** (vetorial) para artigos.
- Topomapas: `contours=6`, `sensors=True`, `cmap="RdBu_r"`, `vlim` simétrico.
- Defina `mne.viz.set_3d_backend("pyvistaqt")` para figuras 3D interativas, ou `"notebook"` em Jupyter.

## Referências

1. MNE-Python. *Visualization* (API). [mne.tools/stable/api/visualization.html](https://mne.tools/stable/api/visualization.html)
2. Gramfort A, Luessi M, Larson E, et al. MEG and EEG data analysis with MNE-Python. *Front Neurosci*. 2013;7:267. [doi:10.3389/fnins.2013.00267](https://doi.org/10.3389/fnins.2013.00267)
3. Schalk G, McFarland DJ, Hinterberger T, Birbaumer N, Wolpaw JR. BCI2000: a general-purpose brain-computer interface (BCI) system. *IEEE Trans Biomed Eng*. 2004;51(6):1034–1043. [doi:10.1109/TBME.2004.827072](https://doi.org/10.1109/TBME.2004.827072)
4. Sullivan CB, Kaszynski AA. PyVista: 3D plotting and mesh analysis through a streamlined interface for the Visualization Toolkit (VTK). *J Open Source Softw*. 2019;4(37):1450. [doi:10.21105/joss.01450](https://doi.org/10.21105/joss.01450)
5. Hunter JD. Matplotlib: a 2D graphics environment. *Comput Sci Eng*. 2007;9(3):90–95. [doi:10.1109/MCSE.2007.55](https://doi.org/10.1109/MCSE.2007.55)
