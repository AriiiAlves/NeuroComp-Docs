# Como usar este guia

O guia foi escrito para ser **consultado**, não necessariamente lido de ponta a ponta. Cada página é autocontida, com definições, figuras, exemplos de código e referências próprias. Abaixo estão roteiros sugeridos conforme o perfil e o objetivo.

## Roteiros por perfil

=== "Médico(a) / profissional de saúde"

    1. [A origem do sinal EEG](01-neurociencia/origem-do-sinal.md): o que o EEG realmente mede, e o que ele **não** mede.
    2. [Faixas de frequência](01-neurociencia/faixas-de-frequencia.md) e [Variantes normais](01-neurociencia/variantes-normais.md).
    3. [Montagens e referências](02-aquisicao/montagens.md) e [Artefatos](02-aquisicao/artefatos.md).
    4. [Leitura visual clínica](04-visualizacao/leitura-clinica.md) e [Visualizador no navegador](../ferramentas/visualizador-de-eeg.md).
    5. [Trilha de aprendizado](05-analise/trilha/index.md), etapas 01 → 06 e depois a [13 · Casos clínicos](05-analise/trilha/13-casos-clinicos.md).
    6. Temas clínicos específicos: [Epilepsia](01-neurociencia/epilepsia.md), [Desordens neurológicas](01-neurociencia/desordens-neurologicas.md), [Neurodivergências](01-neurociencia/neurodivergencias.md), [Transtornos psiquiátricos](01-neurociencia/transtornos-psiquiatricos.md), [Fármacos](01-neurociencia/farmacos.md).

=== "Pesquisador(a) em neurociência"

    1. [Geração de oscilações](01-neurociencia/oscilacoes.md) e [Potenciais relacionados a eventos](01-neurociencia/potenciais-evocados.md).
    2. [Protocolo de coleta](02-aquisicao/protocolo-de-coleta.md) e [Sincronização e marcadores](02-aquisicao/sincronizacao.md).
    3. Toda a seção [BIDS](03-dados/bids-visao-geral.md) e [Eventos, anotações e epochs](03-dados/eventos-anotacoes-epochs.md).
    4. [Pré-processamento](06-preprocessamento/index.md) completo.
    5. Trilha: etapas 04 → 10 (ERPs, espectro, TFR, conectividade, fontes, estatística).

=== "Engenheiro(a) / cientista de dados"

    1. [Fundamentos de eletricidade](02-aquisicao/fundamentos-eletricos.md), [Amplificadores](02-aquisicao/amplificadores.md) e [Teoria do ruído](02-aquisicao/teoria-do-ruido.md).
    2. [Formatos de arquivo](03-dados/formatos.md) e [BIDS: referência completa](03-dados/bids-referencia-schema.md).
    3. [Filtragem digital](06-preprocessamento/filtragem.md).
    4. [Braindecode](05-analise/braindecode.md), [EEGDash](07-datasets/eegdash.md) e trilha: etapas 11 → 13.

## Como as páginas estão organizadas

Toda página segue, quando aplicável, a estrutura:

1. **Resumo** em uma caixa no topo, com o essencial para consulta rápida.
2. **Teoria** com equações (renderizadas em LaTeX), figuras e diagramas.
3. **Prática** com código executável, *checklists* e tabelas de valores de referência.
4. **Armadilhas comuns** em caixas de aviso.
5. **Referências** numeradas, com links DOI.

## Caixas de destaque

!!! note "Nota"
    Informação complementar.

!!! tip "Dica prática"
    Recomendações de uso no dia a dia.

!!! warning "Atenção"
    Erros frequentes que comprometem resultados.

!!! danger "Perigo / segurança"
    Riscos ao paciente, ao equipamento ou à validade científica.

??? example "Exemplo expansível"
    Conteúdo extenso (código longo, listas de canais) fica recolhido para não poluir a leitura.

## Busca

A barra de busca (atalho ++s++ ou ++slash++) indexa todo o conteúdo em português e inglês, inclusive nomes de funções (`compute_psd`, `create_windows_from_events`), nomes de canais (`Fp1`, `E129`) e campos BIDS (`PowerLineFrequency`).

## Executando os exemplos

Os blocos de código usam datasets públicos baixados automaticamente (por exemplo, `mne.datasets.eegbci`, `mne.datasets.sleep_physionet` e EEGDash). Para preparar o ambiente, siga [Instalação e ambiente](05-analise/instalacao.md). O botão :material-content-copy: no canto de cada bloco copia o código.

## Referências

1. Keil A, Debener S, Gratton G, et al. Committee report: publication guidelines and recommendations for studies using electroencephalography and magnetoencephalography. *Psychophysiology*. 2014;51(1):1–21. [doi:10.1111/psyp.12147](https://doi.org/10.1111/psyp.12147)
2. Pernet C, Garrido MI, Gramfort A, et al. Issues and recommendations from the OHBM COBIDAS MEEG committee for reproducible EEG and MEG research. *Nat Neurosci*. 2020;23:1473–1483. [doi:10.1038/s41593-020-00709-0](https://doi.org/10.1038/s41593-020-00709-0)
3. Kane N, Acharya J, Beniczky S, et al. A revised glossary of terms most commonly used by clinical electroencephalographers and updated proposal for the report format of the EEG findings. Revision 2017. *Clin Neurophysiol Pract*. 2017;2:170–185. [doi:10.1016/j.cnp.2017.07.002](https://doi.org/10.1016/j.cnp.2017.07.002)
