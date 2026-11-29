# Passo 2: modelos e UMAPs

!!! abstract "Em uma frase"
    Uma classe `Bench<Modelo>` confere se as janelas servem ao modelo, codifica cada janela uma única vez (guardando os embeddings em cache) e desenha os UMAPs em várias visualizações.

## Exemplo mínimo

```python title="passo2.py"
from models_bench import BenchLabram

bench = BenchLabram(
    "PreProcessed-Datasets/DS006576/PreProcessed-EEG",   # janelas do passo 1
    "DS006576",                                          # nome usado nas pastas de saída
    batch_size=16,                                       # diminua se faltar memória na GPU
)

bench.use_latent_space("windows")      # codifica (só na 1ª vez): um ponto por janela
bench.umap()                           # um PNG por coluna de metadados

for agrupar in ["recording", "subject"]:
    for modo in ["avg", "median", "std"]:
        bench.use_latent_space(modo, group_by=agrupar)   # reaproveita os embeddings
        bench.umap()

BenchLabram.report()                   # PDF só deste modelo, em Reports/
```

Para outro modelo, troque `BenchLabram` por qualquer classe da [tabela de modelos](#modelos-suportados): as chamadas são as mesmas.

## O que acontece, em ordem

```text
janelas no disco ─► confere ─► carrega o modelo ─► adapta ─► codifica ─► cache ─► agrega ─► UMAP ─► PNG
```

**1. Confere antes de carregar.** O construtor verifica canais, posições, duração e unidade **antes** de baixar o modelo. Um dataset incompatível falha logo, e o motivo fica em `benchmark-info.json`.

**2. Adapta as janelas a cada modelo.** Cada modelo declara o que precisa (taxa de amostragem, duração da janela, unidade, canais). As janelas de uma gravação são reunidas num sinal só, reamostradas **uma vez** e cortadas no tamanho do modelo:

![Adaptação das janelas a cada modelo](assets/figuras/adaptacao_janelas.svg){ .fig loading=lazy }
/// caption
**Figura 1.** Uma única saída do passo 1 (janelas de 2 s a 256 Hz) serve a todos os modelos. Depois de adaptadas, as janelas são convertidas para a unidade do modelo e, se o modelo pedir, normalizadas por canal (z-score).
///

**3. Codifica uma vez só.** Os embeddings das janelas ficam salvos em cache. Todas as outras visualizações (`avg`, `median`, `std`, por gravação ou por sujeito) reaproveitam esse cache; só a primeira chamada roda o modelo.

## Modos de visualização

| `mode` | Um ponto por | Cores |
|---|---|---|
| `"windows"` | janela | cada coluna de metadados + o **evento** no centro da janela |
| `"windows-detailed"` | janela | o mesmo, mais um UMAP de eventos **por gravação** e **por sujeito** |
| `"avg"` / `"median"` / `"std"` | gravação ou sujeito (`group_by`) | cada coluna de metadados |

- Colunas `age` usam escala contínua; `subject` rotula cada ponto; as demais usam legenda por categoria.
- Dados de repouso sem anotações não têm gráficos de eventos.
- Parâmetros do UMAP: `metric="cosine"`, `min_dist=0.1`, `random_state=42` (resultado reprodutível), `n_neighbors` 15 (janelas) ou 5 (grupos).

### Agregação: de janelas para sujeitos

Nos modos `avg`, `median` e `std`, a agregação acontece **antes** do UMAP: ele só recebe um vetor por grupo.

![Agregação das janelas por sujeito](assets/figuras/agregacao_umap.svg){ .fig loading=lazy }
/// caption
**Figura 2.** O sujeito sub-01 tem duas gravações. Suas 400 janelas são empilhadas e resumidas (média, mediana ou desvio-padrão de cada uma das 1000 dimensões) num único vetor. Com 50 sujeitos, o UMAP recebe 50 vetores e desenha 50 pontos.
///

- Só o eixo das janelas é resumido; a dimensão do embedding é mantida.
- Todas as janelas pesam igual, não as gravações: gravações mais longas puxam o sujeito para perto de si.
- O `std` de um sujeito inclui também a diferença **entre** as suas gravações.
- `group_by="recording"` faz o mesmo com um grupo por gravação.

## Modelos suportados

| Classe | Taxa | Janela | Unidade | Z-score | Canais | Pesos (Hugging Face) |
|---|---|---|---|---|---|---|
| `BenchBrainomni` | 256 Hz | 2 s | µV | sim | quaisquer · precisa de posições 3D | `OpenTSLab/BrainOmni` |
| `BenchLabram` | 200 Hz | 15 s | µV | — | nomes 10-20 conhecidos pelo LaBraM | `braindecode/labram-pretrained` |
| `BenchCBraMod` | 200 Hz | a do passo 1 | 100 µV | — | quaisquer | `braindecode/cbramod-pretrained` |
| `BenchBENDR` | 256 Hz | 4 s | µV | — | 19 do 10-20 (os que faltam viram zeros) | `braindecode/braindecode-bendr` |
| `BenchBIOT` | 200 Hz | 10 s | µV | — | 18 **bipolares** (`FP1-F7`, …) | `braindecode/biot-pretrained-six-datasets-18chs` |
| `BenchEEGPT` | 256 Hz | 4 s | mV | — | qualquer subconjunto dos seus 62 do 10-20 | `braindecode/eegpt-pretrained` |
| `BenchREVE` | 200 Hz | 10 s | V | sim | quaisquer · precisa de posições 3D | `brain-bzh/reve-base` ⚠️ licença própria |
| `BenchLUNA` | 256 Hz | 5 s | µV | sim | quaisquer · precisa de posições 3D | `PulpBio/LUNA` ⚠️ CC BY-ND 4.0 |

```python
BenchEEGPT.expected_channels()   # lista os nomes de canais que o modelo aceita (sem dados nem pesos)
```

!!! warning "Modelos que escolhem canais pelo nome"
    LaBraM, BENDR, BIOT e EEGPT só reconhecem nomes do sistema 10-20. Toucas com outra nomenclatura precisam ser renomeadas no passo 1; na BioSemi, por exemplo, o canal chamado "C3" fica numa posição frontal, e o modelo o leria errado. O BIOT exige canais **bipolares**: com dados referenciais, ele falha na verificação (veja o [exemplo guiado](exemplo-guiado-sono-ds006576.md#4-quando-um-modelo-nao-roda-o-caso-do-biot)). O BENDR com poucos canais vê quase só zeros.

## Referência rápida da API

**`Bench<Modelo>(windows_path, ds_name, batch_size=16)`**: usa a GPU (CUDA) se houver, senão a CPU.

**`use_latent_space(mode="avg", limit=0, z_score=None, group_by="recording")`**

| Parâmetro | O que faz |
|---|---|
| `mode` | `"windows"`, `"windows-detailed"`, `"avg"`, `"median"` ou `"std"` |
| `group_by` | `"recording"` ou `"subject"`; ignorado nos modos de janelas |
| `z_score` | `None` = padrão do modelo; `True`/`False` força |
| `limit` | Codifica só as N primeiras gravações (`0` = todas). Bom para testar; tem cache separado |

| Outros métodos | O que faz |
|---|---|
| `umap(overwrite=False)` | Ajusta o UMAP e salva um PNG por rótulo; gráficos existentes são pulados |
| `encode_windows(limit=0)` | Devolve os embeddings `[N_janelas, dimensão]` e a gravação de cada janela |
| `report(out_dir=None)` | PDF só deste modelo |

## O que fica no disco

```text
Model-Benchmarks/<modelo>/
├── benchmark-info.json         configuração, avisos, erros e status por dataset
├── latent_space_collection/    embeddings em cache (.pt)
└── umap_plots/<DS>/
    ├── avg/ median/ std/       um PNG por rótulo, por gravação e por sujeito
    └── windows/                PNGs por janela + UMAPs de eventos
```

!!! danger "Cache desatualizado"
    O cache de embeddings só sabe o dataset, o z-score e o `limit`. Se você **refizer o passo 1** ou mudar o modelo, apague `Model-Benchmarks/<modelo>/latent_space_collection/<DS>/` e chame `umap(overwrite=True)`. Senão os gráficos novos usarão embeddings antigos.

Próximo: [Passo 3: relatório e demo.py](passo-3-relatorio-e-demo-py.md).
