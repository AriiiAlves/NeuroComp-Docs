# MNE: fontes, conectividade, estatística e decodificação

!!! abstract "Resumo"
    - **Fontes**: modelo direto (espaço de fontes + BEM + corregistro *trans*) → `make_forward_solution`; inverso com `make_inverse_operator` + `apply_inverse` (métodos **MNE, dSPM, sLORETA, eLORETA**) ou beamformers (`make_lcmv`, `make_dics`) e dipolos (`fit_dipole`). Sem MRI individual, use o **template fsaverage**.
    - **Conectividade**: pacote **`mne-connectivity`** (`spectral_connectivity_epochs` / `_time`: coerência, imCoh, PLV, PLI, wPLI, PPC, Granger…; `envelope_correlation`; `phase_slope_index`).
    - **Estatística**: testes massivos univariados com correção (**cluster-based permutation**, TFCE, FDR, Bonferroni) em `mne.stats`.
    - **Decodificação**: `mne.decoding` (CSP, Xdawn, `SlidingEstimator`, `GeneralizingEstimator`, `Vectorizer`, `Scaler`) integrado ao scikit-learn.

## Localização de fontes

```mermaid
flowchart LR
    MRI["MRI (individual) ou<br/>fsaverage (template)"] --> SRC["setup_source_space<br/>(oct6 ≈ 8 mil fontes/hemisfério)"]
    MRI --> BEM["make_bem_model (3 camadas)<br/>make_bem_solution"]
    DIG["Posições dos eletrodos<br/>(montagem)"] --> TRANS["trans (corregistro<br/>cabeça ↔ MRI)"]
    SRC --> FWD["make_forward_solution"]
    BEM --> FWD
    TRANS --> FWD
    EPO["Epochs / Evoked"] --> COV["compute_covariance<br/>(ruído: baseline)"]
    FWD --> INV["make_inverse_operator"]
    COV --> INV
    INV --> STC["apply_inverse → SourceEstimate<br/>(MNE / dSPM / sLORETA / eLORETA)"]
```

| Função | Descrição |
|---|---|
| `mne.datasets.fetch_fsaverage()` | Baixa o template (BEM e espaço de fontes prontos) |
| `mne.setup_source_space(subject, spacing="oct6")` | Fontes na superfície cortical |
| `mne.make_bem_model(subject, ico=4, conductivity=(0.3, 0.006, 0.3))` | BEM de 3 camadas (cérebro, crânio, pele) |
| `mne.make_bem_solution(surfs)` | Solução BEM |
| `mne.make_sphere_model("auto", "auto", info)` | Modelo esférico (sem MRI) |
| `mne.make_forward_solution(info, trans, src, bem, eeg=True, meg=False)` | Modelo direto (*leadfield*) |
| `mne.compute_covariance(epochs, tmax=0.0, method="shrunk")` | Covariância do ruído |
| `mne.make_ad_hoc_cov(info)` | Covariância diagonal ad hoc (repouso, sem baseline) |
| `mne.minimum_norm.make_inverse_operator(info, fwd, noise_cov, loose=0.2, depth=0.8)` | Operador inverso |
| `mne.minimum_norm.apply_inverse(evoked, inv, lambda2=1/9, method="dSPM")` | Inverso em Evoked |
| `apply_inverse_epochs`, `apply_inverse_raw` | Inverso em epochs/contínuo |
| `mne.beamformer.make_lcmv` / `apply_lcmv` | Beamformer LCMV (domínio do tempo) |
| `mne.beamformer.make_dics` / `apply_dics_csd` | Beamformer DICS (domínio da frequência) |
| `mne.fit_dipole(evoked, cov, bem, trans)` | Dipolo equivalente |
| `mne.read_labels_from_annot("fsaverage", parc="aparc")` | Regiões (Desikan-Killiany, HCP-MMP…) |
| `mne.extract_label_time_course(stcs, labels, src, mode="mean_flip")` | Séries por região |

**`lambda2 = 1/SNR²`**: SNR = 3 para ERPs promediados (λ² = 1/9) e SNR = 1 para ensaios únicos ou dados contínuos.

| Método inverso | Característica |
|---|---|
| **MNE** (mínima norma) | Estimativa de corrente; viés para fontes superficiais |
| **dSPM** | Normalizado pelo ruído (estatística F); bom para mapas estatísticos |
| **sLORETA** | Normalização pela resolução; localização sem viés para fonte única sem ruído |
| **eLORETA** | Ponderação iterativa; localização exata (teórica) para fontes únicas |
| **LCMV / DICS** | Filtros espaciais adaptativos; sensíveis a fontes correlacionadas |

Implementação passo a passo: [Trilha 09](trilha/09-fontes.md).

## Conectividade (`mne-connectivity`)

```python
from mne_connectivity import spectral_connectivity_epochs, spectral_connectivity_time, envelope_correlation

con = spectral_connectivity_epochs(epochs, method=["coh", "wpli"], mode="multitaper",
                                   fmin=8, fmax=13, faverage=True, mt_adaptive=False)
coh = con[0].get_data(output="dense")[:, :, 0]      # matriz (n_ch, n_ch)
```

| Medida | Definição | Sensível à condução de volume? | Observações |
|---|---|---|---|
| Coerência (`coh`) | \(\lvert S_{xy}\rvert / \sqrt{S_{xx}S_{yy}}\) | **Sim** | Amplitude + fase |
| Coerência imaginária (`imcoh`) | \(\text{Im}(S_{xy})/\sqrt{S_{xx}S_{yy}}\) | Não (ignora lag zero) | Nolte et al., 2004 |
| PLV (`plv`) | \(\lvert \langle e^{j\Delta\phi}\rangle \rvert\) | Sim | Lachaux et al., 1999 |
| ciPLV | PLV imaginário corrigido | Não | — |
| PPC (`ppc`) | Consistência de fase par a par | Sim | Sem viés de tamanho de amostra |
| PLI (`pli`) | \(\lvert\langle \text{sign}(\Delta\phi)\rangle\rvert\) | Não | Stam et al., 2007 |
| **wPLI** (`wpli`, `wpli2_debiased`) | PLI ponderado por \(\lvert\text{Im}(S_{xy})\rvert\) | **Não** | Vinck et al., 2011; recomendado para EEG de escalpo |
| Granger (`gc`, `gc_tr`) | Causalidade de Granger em espaço de estados | Parcial (use `gc_tr` como controle) | Direcional |
| PSI (`phase_slope_index`) | Inclinação da fase | Não | Direção do fluxo |
| Correlação de envelope (`envelope_correlation`, `orthogonalize="pairwise"`) | Correlação dos envelopes ortogonalizados | Não (com ortogonalização) | Redes de repouso |

!!! warning "Condução de volume"
    No escalpo, medidas sensíveis a lag zero (coerência, PLV) refletem em grande parte **fontes comuns** vistas por vários eletrodos. Prefira wPLI/imCoh/envelopes ortogonalizados, conectividade em **espaço de fontes** ou CSD, e compare com dados substitutos (*surrogates*). Veja [Bastos & Schoffelen (2016)](https://doi.org/10.3389/fnsys.2015.00175).

## Estatística (`mne.stats`)

| Função | Uso |
|---|---|
| `permutation_cluster_1samp_test(X, threshold, n_permutations, tail, adjacency)` | Um grupo / diferença pareada (ex.: condição A − B por sujeito), dados (n_obs, tempo[, freq]) |
| `permutation_cluster_test([X1, X2], ...)` | Grupos independentes (F) |
| `spatio_temporal_cluster_1samp_test(X, adjacency=...)` | Sujeitos × tempo × canais |
| `spatio_temporal_cluster_test([X1, X2], adjacency=...)` | Grupos × tempo × canais |
| `mne.channels.find_ch_adjacency(info, "eeg")` | Matriz de vizinhança espacial |
| `mne.stats.combine_adjacency(n_freqs, n_times, adj)` | Vizinhança combinada (freq × tempo × espaço) |
| `permutation_t_test(X, n_permutations)` | t máximo (controle FWER) |
| `fdr_correction(pvals, alpha=0.05)` | Benjamini-Hochberg |
| `bonferroni_correction(pvals)` | Bonferroni |
| `f_mway_rm(data, factor_levels, effects)` | ANOVA de medidas repetidas |
| `linear_regression(epochs, design_matrix)` | Regressão massiva (mass-univariate) |
| `linear_regression_raw(raw, events, ...)` | rERP: deconvolução de respostas sobrepostas |
| `bootstrap_confidence_interval(arr)` | IC por bootstrap |

`threshold=dict(start=0, step=0.2)` ativa o **TFCE**. Interpretação correta: o teste de cluster controla o erro do tipo I para a hipótese "**há** diferença", mas **não** localiza com precisão o início ou a extensão do efeito ([Sassenhagen & Draschkow, 2019](https://doi.org/10.1111/psyp.13335)). Veja [Trilha 10](trilha/10-estatistica.md).

![Teste de permutação por clusters](../assets/figuras/cluster_permutacao.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Dados simulados de 20 sujeitos com um efeito real centrado em 400 ms, testados com `mne.stats.permutation_cluster_1samp_test`. (A) Calcula-se t em cada ponto; pontos vizinhos acima do limiar de formação (|t| > 2,09) formam clusters, e a soma dos t de cada um é a sua massa. (B) Trocando aleatoriamente o sinal da diferença de cada sujeito 2000 vezes, obtém-se a distribuição nula da maior massa. O cluster real (massa 127) excede todas as permutações (p = 0,0005); os outros, pequenos, não são significativos. O teste diz que **há** efeito, não onde exatamente ele começa ou termina.
///

## Decodificação (`mne.decoding`)

| Classe/função | Uso |
|---|---|
| `CSP(n_components=4, reg=None, log=True)` | *Common Spatial Patterns* (imagética motora) |
| `SPoC`, `SSD` | Regressão de potência; decomposição espaço-espectral |
| `Xdawn` / `XdawnTransformer` | Filtros espaciais para ERPs (P300) |
| `Vectorizer()` | Achata (canais × tempo) para o scikit-learn |
| `Scaler(info, scalings="mean")` | Padroniza por canal |
| `SlidingEstimator(clf, scoring="roc_auc")` | Decodificação ponto a ponto no tempo |
| `GeneralizingEstimator(clf)` | Generalização temporal (treina em t, testa em t′) ([King & Dehaene, 2014](https://doi.org/10.1016/j.tics.2014.01.002)) |
| `cross_val_multiscore(est, X, y, cv)` | Validação cruzada para estimadores com saída multidimensional |
| `LinearModel` + `get_coef(..., "patterns_", inverse_transform=True)` | **Padrões** interpretáveis ([Haufe et al., 2014](https://doi.org/10.1016/j.neuroimage.2013.10.067)) |
| `PSDEstimator`, `FilterEstimator`, `TemporalFilter`, `TimeFrequency` | Transformadores de pré-processamento em pipelines |
| `ReceptiveField`, `TimeDelayingRidge` | Funções de resposta temporal (TRF) |

Implementação: [Trilha 11](trilha/11-ml-classico.md).

## Referências

1. Hämäläinen MS, Ilmoniemi RJ. Interpreting magnetic fields of the brain: minimum norm estimates. *Med Biol Eng Comput*. 1994;32(1):35–42. [doi:10.1007/BF02512476](https://doi.org/10.1007/BF02512476)
2. Dale AM, Liu AK, Fischl BR, et al. Dynamic statistical parametric mapping: combining fMRI and MEG for high-resolution imaging of cortical activity. *Neuron*. 2000;26(1):55–67. [doi:10.1016/S0896-6273(00)81138-1](https://doi.org/10.1016/S0896-6273(00)81138-1)
3. Pascual-Marqui RD. Standardized low-resolution brain electromagnetic tomography (sLORETA): technical details. *Methods Find Exp Clin Pharmacol*. 2002;24(Suppl D):5–12. [PubMed](https://pubmed.ncbi.nlm.nih.gov/12575463/)
4. Pascual-Marqui RD. Discrete, 3D distributed, linear imaging methods of electric neuronal activity. Part 1: exact, zero error localization. *arXiv*. 2007. [arXiv:0710.3341](https://arxiv.org/abs/0710.3341)
5. Van Veen BD, van Drongelen W, Yuchtman M, Suzuki A. Localization of brain electrical activity via linearly constrained minimum variance spatial filtering. *IEEE Trans Biomed Eng*. 1997;44(9):867–880. [doi:10.1109/10.623056](https://doi.org/10.1109/10.623056)
6. Michel CM, Brunet D. EEG source imaging: a practical review of the analysis steps. *Front Neurol*. 2019;10:325. [doi:10.3389/fneur.2019.00325](https://doi.org/10.3389/fneur.2019.00325)
7. Bastos AM, Schoffelen JM. A tutorial review of functional connectivity analysis methods and their interpretational pitfalls. *Front Syst Neurosci*. 2016;9:175. [doi:10.3389/fnsys.2015.00175](https://doi.org/10.3389/fnsys.2015.00175)
8. Nolte G, Bai O, Wheaton L, et al. Identifying true brain interaction from EEG data using the imaginary part of coherency. *Clin Neurophysiol*. 2004;115(10):2292–2307. [doi:10.1016/j.clinph.2004.04.029](https://doi.org/10.1016/j.clinph.2004.04.029)
9. Lachaux JP, Rodriguez E, Martinerie J, Varela FJ. Measuring phase synchrony in brain signals. *Hum Brain Mapp*. 1999;8(4):194–208. [doi:10.1002/(SICI)1097-0193(1999)8:4<194::AID-HBM4>3.0.CO;2-C](https://doi.org/10.1002/(SICI)1097-0193(1999)8:4%3C194::AID-HBM4%3E3.0.CO;2-C)
10. Stam CJ, Nolte G, Daffertshofer A. Phase lag index: assessment of functional connectivity from multi channel EEG and MEG with diminished bias from common sources. *Hum Brain Mapp*. 2007;28(11):1178–1193. [doi:10.1002/hbm.20346](https://doi.org/10.1002/hbm.20346)
11. Vinck M, Oostenveld R, van Wingerden M, Battaglia F, Pennartz CMA. An improved index of phase-synchronization for electrophysiological data in the presence of volume-conduction, noise and sample-size bias. *NeuroImage*. 2011;55(4):1548–1565. [doi:10.1016/j.neuroimage.2011.01.055](https://doi.org/10.1016/j.neuroimage.2011.01.055)
12. Hipp JF, Hawellek DJ, Corbetta M, Siegel M, Engel AK. Large-scale cortical correlation structure of spontaneous oscillatory activity. *Nat Neurosci*. 2012;15:884–890. [doi:10.1038/nn.3101](https://doi.org/10.1038/nn.3101)
13. Maris E, Oostenveld R. Nonparametric statistical testing of EEG- and MEG-data. *J Neurosci Methods*. 2007;164(1):177–190. [doi:10.1016/j.jneumeth.2007.03.024](https://doi.org/10.1016/j.jneumeth.2007.03.024)
14. Smith SM, Nichols TE. Threshold-free cluster enhancement. *NeuroImage*. 2009;44(1):83–98. [doi:10.1016/j.neuroimage.2008.03.061](https://doi.org/10.1016/j.neuroimage.2008.03.061)
15. Sassenhagen J, Draschkow D. Cluster-based permutation tests of MEG/EEG data do not establish significance of effect latency or location. *Psychophysiology*. 2019;56(6):e13335. [doi:10.1111/psyp.13335](https://doi.org/10.1111/psyp.13335)
16. King JR, Dehaene S. Characterizing the dynamics of mental representations: the temporal generalization method. *Trends Cogn Sci*. 2014;18(4):203–210. [doi:10.1016/j.tics.2014.01.002](https://doi.org/10.1016/j.tics.2014.01.002)
17. Haufe S, Meinecke F, Görgen K, et al. On the interpretation of weight vectors of linear models in multivariate neuroimaging. *NeuroImage*. 2014;87:96–110. [doi:10.1016/j.neuroimage.2013.10.067](https://doi.org/10.1016/j.neuroimage.2013.10.067)
18. Smith NJ, Kutas M. Regression-based estimation of ERP waveforms: II. Nonlinear effects, overlap correction, and practical considerations. *Psychophysiology*. 2015;52(2):169–181. [doi:10.1111/psyp.12320](https://doi.org/10.1111/psyp.12320)
