# Compartilhamento, anonimização e ética

!!! abstract "Resumo"
    Compartilhar EEG exige **consentimento adequado**, **base legal** (LGPD no Brasil, GDPR na UE, HIPAA nos EUA), **desidentificação** (remover nomes, datas de nascimento, datas de exame e IDs do cabeçalho dos arquivos e metadados; deslocar datas; vídeo e MRI de face são altamente identificáveis), **licença** clara (CC0 é o padrão do OpenNeuro) e **repositório** adequado (OpenNeuro, NEMAR, PhysioNet, Zenodo/OSF, ou repositórios controlados para dados clínicos sensíveis). Os princípios **FAIR** guiam a qualidade do compartilhamento.

## Marco legal e ético (Brasil e internacional)

| Norma | Pontos-chave para EEG |
|---|---|
| **LGPD** (Lei 13.709/2018) | Dados de saúde são **dados pessoais sensíveis** (art. 5º, II). Tratamento com consentimento específico ou outra base legal (ex.: pesquisa por órgão de pesquisa, art. 11, II, c, com anonimização sempre que possível). **Dados anonimizados** não são dados pessoais (art. 12), salvo se a anonimização puder ser revertida com esforço razoável |
| **Resolução CNS 466/2012 e 510/2016** | Pesquisa com seres humanos; aprovação por **CEP/CONEP**; TCLE |
| **Resolução CNS 441/2011** | Armazenamento e uso de material biológico e dados em biobancos/biorrepositórios (consentimento para uso futuro) |
| **GDPR** (UE) | Dados de saúde como categoria especial (art. 9); pseudonimizados ainda são dados pessoais |
| **HIPAA Safe Harbor** (EUA) | 18 identificadores a remover (nomes, datas exceto ano, idades > 89, etc.) |
| **Declaração de Helsinque** | Princípios éticos gerais |

!!! warning "Consentimento para compartilhamento"
    Inclua no TCLE, **desde o início**, a permissão para compartilhamento público de dados desidentificados (modelos de linguagem: *Open Brain Consent*; [Bannier et al., 2021](https://doi.org/10.1002/hbm.25351)). Sem isso, compartilhar depois pode ser impossível.

## Desidentificação: o que remover ou alterar

| Local | Risco | Ação |
|---|---|---|
| **Cabeçalho EDF** (campos "patient ID" e "recording ID", data/hora) | Nome, prontuário, nascimento, data do exame | `mne.io.anonymize_info`, `raw.anonymize(daysback=...)`, `write_raw_bids(..., anonymize=...)` |
| Cabeçalhos BrainVision, EEGLAB, FIF | Campos de sujeito, datas | Idem |
| Anotações/eventos | Comentários do técnico com nomes ou dados clínicos | Revisar e limpar `description` |
| Nomes de arquivo e pastas | Nomes, datas | Usar pseudônimos (`sub-01`) |
| `participants.tsv` | Datas, combinações raras (idade + diagnóstico raro + cidade) | Idade em vez de data; agregar categorias raras |
| Vídeo-EEG | Rosto e voz | Em geral, **não compartilhar publicamente** |
| MRI estrutural | Reconstrução facial | *Defacing* (pydeface, mri_deface) |
| `scans.tsv` / `acq_time` | Datas | Deslocar datas de forma consistente (*date shifting*) |

```python
# Deslocar datas e remover identificadores (mantendo intervalos entre sessões)
from mne_bids import get_anonymization_daysback
daysback_min, daysback_max = get_anonymization_daysback(lista_de_raws)
write_raw_bids(raw, bp, anonymize=dict(daysback=daysback_min, keep_his=False))  # use o mesmo valor para todos os sujeitos
```

!!! danger "O próprio EEG pode identificar"
    Características do EEG (ex.: espectro individual) permitem **reidentificar** pessoas entre registros com alta acurácia, como uma "impressão digital cerebral". Isso não impede o compartilhamento desidentificado, mas reforça a necessidade de base legal, acordos de uso e avaliação de risco para dados clínicos sensíveis.

## Licenças

| Licença | Permite | Exige | Uso típico |
|---|---|---|---|
| **CC0** | Tudo | Nada (cita-se por boas práticas) | **OpenNeuro** (obrigatória), dados públicos |
| CC-BY 4.0 | Tudo | Atribuição | Zenodo, OSF |
| CC-BY-NC | Uso não comercial | Atribuição | Restrições comerciais |
| **Acordo de uso de dados (DUA)** | Conforme contrato | Credenciamento, propósito | PhysioNet *credentialed*, TUH (registro), dados clínicos |

## Repositórios

| Repositório | Tipo | Formato | Acesso | Observações |
|---|---|---|---|---|
| **OpenNeuro** | Público, gratuito | **BIDS obrigatório** | Aberto (CC0); DOI por versão | Distribuição via DataLad/S3; maior repositório de BIDS |
| **NEMAR** | Público (espelho de OpenNeuro M/EEG + computação) | BIDS | Aberto | Integração com EEGLAB e HPC (SDSC) e com o EEGDash |
| **PhysioNet** | Público ou credenciado | WFDB, EDF | Aberto ou com treinamento CITI + DUA | Sleep-EDF, CHB-MIT, EEGBCI, Siena, CAP |
| **TUH EEG Corpus** | Mediante registro | EDF | Formulário de solicitação | Maior corpus clínico (> 25.000 sessões) |
| **Zenodo / OSF / Figshare** | Genérico | Qualquer | Aberto | DOI; limites de tamanho |
| **EBRAINS** | Europeu | Vários | Aberto/controlado | Human Brain Project |
| **NDA** (NIH) | Controlado | Vários | DUA institucional | Autismo, saúde mental (EUA) |
| **CONP**, **brainlife.io** | Plataformas | BIDS | Aberto | Canadá; processamento na nuvem |

Busca unificada em centenas desses datasets: [EEGDash](../07-datasets/eegdash.md).

## Checklist FAIR para datasets de EEG

- [ ] **Findable**: DOI, título e descrição ricos, palavras-chave, indexação (OpenNeuro, EEGDash).
- [ ] **Accessible**: protocolo aberto (HTTPS/S3/DataLad), licença explícita, metadados acessíveis mesmo se os dados forem restritos.
- [ ] **Interoperable**: BIDS validado, HED nos eventos, formatos abertos, unidades SI.
- [ ] **Reusable**: README detalhado, scripts em `code/`, versão (`CHANGES`), proveniência, critérios de inclusão, problemas conhecidos.

## Relatando a análise (reprodutibilidade)

Use as recomendações **COBIDAS MEEG** ([Pernet et al., 2020](https://doi.org/10.1038/s41593-020-00709-0)) e as diretrizes da SPR ([Keil et al., 2014](https://doi.org/10.1111/psyp.12147)) para relatar: aquisição, pré-processamento (parâmetros e ordem), estatística e disponibilidade de dados e código.

## Referências

1. Brasil. Lei nº 13.709, de 14 de agosto de 2018. Lei Geral de Proteção de Dados Pessoais (LGPD). [planalto.gov.br](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)
2. Conselho Nacional de Saúde. Resolução nº 466, de 12 de dezembro de 2012. [conselho.saude.gov.br](https://conselho.saude.gov.br/resolucoes/2012/Reso466.pdf)
3. Bannier E, Barker G, Borghesani V, et al. The Open Brain Consent: informing research participants and obtaining consent to share brain imaging data. *Hum Brain Mapp*. 2021;42(7):1945–1951. [doi:10.1002/hbm.25351](https://doi.org/10.1002/hbm.25351)
4. Wilkinson MD, Dumontier M, Aalbersberg IJ, et al. The FAIR Guiding Principles for scientific data management and stewardship. *Sci Data*. 2016;3:160018. [doi:10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18)
5. Markiewicz CJ, Gorgolewski KJ, Feingold F, et al. The OpenNeuro resource for sharing of neuroscience data. *eLife*. 2021;10:e71774. [doi:10.7554/eLife.71774](https://doi.org/10.7554/eLife.71774)
6. Delorme A, Truong D, Youn C, et al. NEMAR: an open access data, tools and compute resource operating on neuroelectromagnetic data. *Database*. 2022;2022:baac096. [doi:10.1093/database/baac096](https://doi.org/10.1093/database/baac096)
7. Goldberger AL, Amaral LAN, Glass L, et al. PhysioBank, PhysioToolkit, and PhysioNet: components of a new research resource for complex physiologic signals. *Circulation*. 2000;101(23):e215–e220. [doi:10.1161/01.CIR.101.23.e215](https://doi.org/10.1161/01.CIR.101.23.e215)
8. Obeid I, Picone J. The Temple University Hospital EEG Data Corpus. *Front Neurosci*. 2016;10:196. [doi:10.3389/fnins.2016.00196](https://doi.org/10.3389/fnins.2016.00196)
9. Pernet C, Garrido MI, Gramfort A, et al. Issues and recommendations from the OHBM COBIDAS MEEG committee for reproducible EEG and MEG research. *Nat Neurosci*. 2020;23:1473–1483. [doi:10.1038/s41593-020-00709-0](https://doi.org/10.1038/s41593-020-00709-0)
10. Keil A, Debener S, Gratton G, et al. Committee report: publication guidelines and recommendations for studies using electroencephalography and magnetoencephalography. *Psychophysiology*. 2014;51(1):1–21. [doi:10.1111/psyp.12147](https://doi.org/10.1111/psyp.12147)
11. Halchenko YO, Meyer K, Poldrack B, et al. DataLad: distributed system for joint management of code, data, and their relationship. *J Open Source Softw*. 2021;6(63):3262. [doi:10.21105/joss.03262](https://doi.org/10.21105/joss.03262)
