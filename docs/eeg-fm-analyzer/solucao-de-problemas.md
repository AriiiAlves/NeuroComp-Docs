# Solução de problemas

Os problemas mais comuns, do sintoma para a causa. Para cada modelo, o arquivo `Model-Benchmarks/<modelo>/benchmark-info.json` e, no passo 1, o `params.json` costumam dizer exatamente o que aconteceu.

## Passo 1: pré-processamento

??? question "O script parou esperando eu digitar algo"
    Duas situações pedem resposta no teclado: a **detecção automática de montagem** (quando mais de uma montagem serve) e a pergunta **"os parâmetros mudaram"** (quando eles diferem do `params.json` salvo). Rodando sem supervisão (`nohup`, servidor), passe sempre `montage=` e use um `output_dir` novo quando mudar parâmetros.

??? question "Erro ao enviar a função de canais para os processos (pickling)"
    A função `channels_treatment` precisa estar no **nível do módulo**: nada de `lambda`, nem função definida dentro de outra função ou dentro do `if __name__ == "__main__":`. Ela é enviada a cada processo paralelo.

??? question "Os canais não ganham posição / a montagem não encaixa"
    Os nomes precisam ser **idênticos** aos da montagem, com maiúsculas e minúsculas. Remova prefixos e sufixos (`EEG_Fp1`, `Fp1-REF`), troque nomes antigos (`T3`→`T7`) e remova canais sem posição no escalpo (`Status`, `Trigger`). Consulte os nomes no [Catálogo de sistemas de eletrodos](../eeg/02-aquisicao/catalogo-de-eletrodos.md). Prefira `colin27_*` a `standard_*`.

??? question "Muitas gravações descartadas"
    Veja o motivo em `params.json["dropped"]`. Se for **"Too many bad channels"**, aumente `bad_ch_tolerance` (por exemplo, de 0,15 para 0,2) ou investigue a qualidade do registro. Se for **"Processing error"**, rode só aquela gravação com `n_jobs=1` para ver o erro completo.

??? question "A remoção de artefatos não fez nada"
    Ela só atua se a gravação tiver canais com **tipo** `eog` ou `ecg`. Defina os tipos na função de canais: `raw.set_channel_types({"LOC": "eog", "EKG": "ecg"}, on_unit_change="ignore")`.

??? question "Faltou memória"
    Diminua `n_jobs`: cada processo segura uma gravação inteira na memória enquanto roda a ICA.

??? question "Demora muito para começar"
    Importar MNE e Braindecode é lento em discos de rede, e cada processo paralelo importa tudo de novo. Use um disco local. Para testes, use `subject_limit=2` e `ransac=False`.

??? question "Mudei o dataset e as gravações ficaram trocadas"
    As gravações são identificadas pela **posição** no dataset. Uma nova versão do dataset ou outro `file_filter` muda a ordem: use um `output_dir` novo.

## Passo 2: modelos

??? question "O modelo falha logo ao ser criado"
    É a verificação inicial: canais, posições, duração ou unidade não servem ao modelo. Leia o `benchmark-info.json`. Casos típicos: o **BIOT** exige canais bipolares; modelos que escolhem canais pelo nome (LaBraM, BENDR, BIOT, EEGPT) não reconhecem nomes fora do 10-20; BrainOmni, REVE e LUNA precisam de posições 3D. Para ver o que um modelo aceita: `BenchEEGPT.expected_channels()`.

??? question "Aviso de que as janelas não parecem estar em volts"
    O `value_multiplier` do passo 1 estava errado (provavelmente o arquivo está em µV e precisava de `1e-6`). Refaça o passo 1 numa pasta nova e apague o cache de embeddings.

??? question "Faltou memória na GPU (CUDA out of memory)"
    Diminua `batch_size` ao criar o modelo, por exemplo `BenchLabram(..., batch_size=4)`.

??? question "Refiz o passo 1 e os UMAPs não mudaram"
    O cache de embeddings não percebe a mudança. Apague `Model-Benchmarks/<modelo>/latent_space_collection/<DS>/` e rode `umap(overwrite=True)`.

??? question "O UMAP parece aleatório"
    Com poucos pontos (cerca de 10 sujeitos), os gráficos agregados refletem quase só ruído. Olhe também a visualização por janela e outras cores (sujeito, sexo). Com o BENDR e poucos canais, o modelo vê quase só zeros.

??? question "Os gráficos de eventos não aparecem"
    Dados de repouso sem anotações não têm eventos. Quando há, o rótulo de cada janela é o evento no **centro** dela; janelas longas (os 15 s do LaBraM) podem atravessar vários eventos.

## Passo 3: relatório

??? question "O PDF ficou enorme"
    O modo `windows-detailed` gera grades grandes (um relatório de 8 modelos × 5 datasets chega a cerca de 220 MB). Use `"windows"` ou monte relatórios menores com `UMAPReport(..., models=[...])`.

??? question "\"No model folder found\""
    O relatório não achou `Model-Benchmarks/`. Rode a partir da pasta do repositório e confira se o passo 2 terminou.
