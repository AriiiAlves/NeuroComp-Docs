# Exemplo guiado: sono (ds006576)

!!! abstract "Em uma frase"
    Resultados reais da ferramenta num dataset de sono, lidos passo a passo: a limpeza funcionou? Quais gravações caíram e por quê? O que os UMAPs mostram? E o que fazer quando um modelo não roda?

Não é preciso rodar nada: as imagens e os arquivos vêm da pasta [`Examples/`](https://github.com/AriiiAlves/EEG-FM-Analyzer/tree/main/Examples) do repositório.

## O dataset

O [ds006576](https://openneuro.org/datasets/ds006576) tem **uma gravação de EEG em repouso por sujeito** (64 canais), e cada sujeito pertence a um grupo: **WAKE**, **REM** ou **NREM**. A pergunta é: algum modelo separa esses grupos sem nunca ter visto os rótulos?

Parâmetros usados no passo 1, tirados do `params.json`:

| Parâmetro | Valor |
|---|---|
| Montagem | `colin27_1020` (nomes `EEG_Fp1` renomeados para `Fp1`) |
| Passa-banda | 0,1–75 Hz |
| Notch | 50 e 60 Hz |
| Tolerância a canais ruins | 0,2 (até 12 de 64 canais) |
| Canais ruins | pyprep + RANSAC; artefatos por ICA |
| Saída | 256 Hz, janelas de 512 amostras (2 s), referência média |

## 1. A limpeza funcionou? PSDs antes e depois

O PSD mostra a potência de cada canal por frequência; cada linha é um canal, com a cor da sua posição na cabeça (no canto superior direito).

![PSD antes da limpeza, sujeito 110](assets/exemplos/psd_antes_rec6.png){ .fig loading=lazy }
/// caption
**Figura 1.** Gravação 6, sujeito 110 (WAKE), **antes** da limpeza. O eixo vai até 256 Hz porque o registro original tem 512 Hz. Há um pico enorme em **60 Hz** (rede elétrica) e seus harmônicos (120 e 180 Hz), e duas linhas muito acima das outras: canais ruins.
///

![PSD depois da limpeza, sujeito 110](assets/exemplos/psd_depois_rec6.png){ .fig loading=lazy }
/// caption
**Figura 2.** A mesma gravação **depois** da limpeza. Os dois notches aparecem como vales em 50 e 60 Hz; o passa-baixa de 75 Hz (linha tracejada) derruba a potência acima dele; o eixo termina em 128 Hz porque o sinal foi reamostrado para 256 Hz. Os canais interpolados aparecem como linhas cinza tracejadas e círculos vazios na cabeça. Os canais agora formam um feixe compacto.
///

Os topomapas mostram a mesma coisa no espaço, por banda de frequência:

![Topomapas antes](assets/exemplos/topomap_antes_rec6.png){ .fig loading=lazy }
![Topomapas depois](assets/exemplos/topomap_depois_rec6.png){ .fig loading=lazy }
/// caption
**Figura 3.** Em cima, **antes**: um único canal ruim tem tanta potência que domina o mapa de todas as bandas, e nada mais aparece. Embaixo, **depois**: com o canal interpolado, surge o padrão fisiológico esperado num sujeito acordado, com o **alfa** máximo na região occipital. O delta concentrado na borda frontal provavelmente vem de movimentos oculares residuais.
///

!!! tip "O que procurar no `after/`"
    Picos de 50/60 Hz que sumiram, canais formando um feixe sem linhas isoladas muito acima das outras e topomapas com padrões fisiológicos (alfa posterior, por exemplo) em vez de um único ponto quente.

## 2. Gravações descartadas

Das 67 gravações, **12 foram descartadas** e **55 seguiram** para os modelos. O motivo de cada uma fica no `params.json`:

```json
"recording_8": {
    "subject": "112",
    "reason": "Too many bad channels",
    "n_bad_channels": 14,
    "n_total_channels": 64
}
```

![PSD da gravação descartada](assets/exemplos/psd_antes_rec8_descartada.png){ .fig loading=lazy }
/// caption
**Figura 4.** Gravação 8, sujeito 112 (REM), descartada. Vários canais têm potência alta em toda a faixa de frequências, típico de mau contato. Foram 14 canais ruins de 64, acima do limite de 12 (20 %), por isso a gravação foi descartada já na etapa 1 e não tem gráfico `after/`.
///

| Motivo | Gravações |
|---|---|
| Canais ruins demais (13 a 22 de 64) | 10 |
| Erro durante o processamento | 2 |

Se perder 18 % das gravações for demais para a sua pergunta, há duas saídas: aumentar `bad_ch_tolerance` (mais canais interpolados por gravação) ou inspecionar as descartadas e corrigir a causa. Para tentar de novo uma gravação, apague a entrada dela em `params.json["dropped"]`.

## 3. O que os UMAPs mostram

### Por janela × por sujeito

![UMAP do LaBraM, um ponto por janela](assets/exemplos/umap_labram_janelas.png){ .fig loading=lazy }
/// caption
**Figura 5.** LaBraM, **um ponto por janela**. Milhares de pontos formam uma nuvem grande em que os grupos se sobrepõem, com os WAKE concentrados na parte de cima. As ilhas pequenas, de uma cor só, costumam ser janelas de uma mesma gravação.
///

![UMAP do LaBraM, um ponto por sujeito](assets/exemplos/umap_labram_sujeitos.png){ .fig loading=lazy }
/// caption
**Figura 6.** LaBraM, **um ponto por sujeito** (média dos embeddings). Sem nenhum ajuste, os sujeitos WAKE formam um grupo próprio à direita, enquanto REM e NREM continuam misturados à esquerda.
///

A agregação por sujeito tira o "ruído" de janela para janela e revela a estrutura de cada pessoa. Por outro lado, deixa poucos pontos (55 aqui): conclusões precisam de cautela.

### Comparando os modelos

![UMAPs por sujeito de seis modelos](assets/exemplos/umaps_modelos.png){ .fig loading=lazy }
/// caption
**Figura 7.** O mesmo dataset, um ponto por sujeito, em seis modelos. **LaBraM** e **EEGPT** isolam a maioria dos sujeitos WAKE numa ilha própria; **CBraMod** e **BrainOmni** mostram só uma tendência. Em **LUNA** e **REVE**, as ilhas misturam os três grupos: esses modelos estão separando os sujeitos por outra característica.
///

Quando as ilhas não correspondem ao grupo, vale abrir os gráficos da mesma visualização coloridos por **sexo**, **sujeito** ou **tarefa**, que a ferramenta também gera, para descobrir o que o modelo está separando.

## 4. Quando um modelo não roda: o caso do BIOT

Cada modelo registra o que aconteceu em `Model-Benchmarks/<modelo>/benchmark-info.json`. No LaBraM, os avisos só descrevem a adaptação, e o status é `ok`:

```json
"warnings": [
    "Model channels missing in the recording (64/128): [...]",
    "Windows at 256.0 Hz will be resampled to 200 Hz",
    "Windows of 400 samples will be regrouped into windows of 3000 samples (the incomplete last window of each recording is dropped)"
],
"status": "ok"
```

O primeiro aviso é normal: o LaBraM conhece 128 nomes de canais, e a touca tem 64. Os outros dois são a [adaptação das janelas](passo-2-modelos-e-umaps.md#o-que-acontece-em-ordem): de 256 para 200 Hz, e de 2 s para os 15 s do LaBraM.

Já o BIOT terminou em erro:

```json
"errors": [
    "Recording 0 (subject 104): only 0 usable channels (minimum: 1)",
    "...",
    "Model skipped: ValueError: [biot] Windows do not fit the model specifications (55 errors). See the report above."
],
"status": "error"
```

O BIOT só aceita 18 canais **bipolares** (`FP1-F7`, `F7-T7`…), e este dataset está em referência média. Nenhum canal serviu, então a verificação inicial descartou o modelo **antes** de baixar os pesos. Num `demo.py`, o modelo é pulado e os outros continuam; no PDF, o erro aparece no início da seção do dataset.

!!! tip "Resumo do exemplo"
    1. Confira os PSDs e topomapas em `after/` antes de olhar qualquer UMAP.
    2. Leia o `params.json`: quantas gravações caíram e por quê.
    3. Compare **janelas** e **sujeitos**, e sempre mais de uma cor.
    4. Leia o `benchmark-info.json` de cada modelo: avisos explicam a adaptação; erros explicam quem ficou de fora.
