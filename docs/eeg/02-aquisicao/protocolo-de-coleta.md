# Protocolo de coleta

!!! abstract "Resumo"
    Um bom registro de EEG depende de **preparo** (participante, sala, equipamento), **colocação precisa** dos eletrodos (medição 10-20 ou touca do tamanho certo), **impedâncias baixas e equilibradas**, **verificação visual do sinal antes de começar**, **instruções claras** (relaxar mandíbula, reduzir piscadas, olhar fixo), **ativações padronizadas** (no clínico: abertura/fechamento ocular, hiperventilação, fotoestimulação, sono) e **documentação completa** (eventos, intercorrências, medicação, horários). Esta página traz um passo a passo e *checklists* imprimíveis.

## Visão geral

```mermaid
flowchart TD
    P1["1. Antes do dia<br/>orientações ao participante"] --> P2["2. Preparar sala e equipamento<br/>teste do amplificador"]
    P2 --> P3["3. Acolhimento<br/>consentimento, anamnese, medicação"]
    P3 --> P4["4. Medir a cabeça<br/>(touca ou 10-20)"]
    P4 --> P5["5. Preparar a pele<br/>e aplicar eletrodos + gel"]
    P5 --> P6["6. Impedâncias<br/>(< 5–10 kΩ passivos)"]
    P6 --> P7["7. Inspecionar o sinal<br/>piscar, apertar dentes, alfa OF"]
    P7 --> P8["8. Registro<br/>tarefa/ativações + marcadores"]
    P8 --> P9["9. Ao final<br/>impedâncias finais, anotações"]
    P9 --> P10["10. Limpeza, backup<br/>e conversão para BIDS"]
```

## 1. Orientações prévias ao participante/paciente

- **Cabelo limpo e seco**, sem óleos, cremes, gel, laquê, tranças apertadas ou extensões.
- Manter medicações habituais (salvo orientação médica) e **listar todas**.
- Alimentar-se normalmente (hipoglicemia altera o EEG).
- **Privação de sono** (quando indicada): dormir no máximo 4 h (adultos) ou conforme o protocolo pediátrico. Não consumir cafeína nas horas anteriores.
- Para pesquisa: evitar cafeína e nicotina por período padronizado; registrar a qualidade do sono na noite anterior.

## 2. Sala e equipamento

- [ ] Temperatura amena (20–23 °C): calor causa **suor** e artefatos lentos.
- [ ] Iluminação adequada e baixo ruído. Desligar fontes desnecessárias (carregadores, monitores próximos, ventiladores).
- [ ] Cadeira confortável com apoio de cabeça, ou maca.
- [ ] Amplificador carregado ou ligado a fonte isolada. Testar com **calibração** (sinal de teste interno ou gerador).
- [ ] Software de registro configurado: taxa de amostragem, filtros de **registro** (largos), canais, tipos e nomes, marcadores.
- [ ] Sincronização de estímulos testada (fotodiodo; ver [Sincronização](sincronizacao.md)).
- [ ] Toucas de tamanhos variados, gel, seringas com ponta romba, gel abrasivo, álcool 70 %, fita métrica, lápis dermográfico, toalhas.

## 3. Acolhimento e documentação

- Consentimento informado (pesquisa: aprovação no **CEP/CONEP**, LGPD).
- Anamnese dirigida: idade, lateralidade (Edinburgh), visão/audição, histórico neurológico/psiquiátrico, **medicações (com horário da última dose)**, horas de sono, cafeína, nicotina, ciclo menstrual (em alguns protocolos).
- Explicar o procedimento: é indolor, não "dá choque", não "lê pensamentos".

## 4. Medição e colocação

=== "Com touca"

    1. Medir a **circunferência da cabeça** na altura de Fpz–T7–Oz–T8 (≈ 10 % acima do násio e do ínio).
    2. Escolher o tamanho de touca correspondente (ex.: 54, 56, 58 cm).
    3. Posicionar **Cz** no ponto médio entre násio e ínio **e** entre os pontos pré-auriculares (medir com a fita).
    4. Verificar a simetria: Fpz a ~10 % acima do násio; distâncias iguais à esquerda e à direita.
    5. Fixar a cinta do queixo (sem apertar a ponto de causar desconforto ou EMG).

=== "Sistema 10-20 manual (eletrodos de copo)"

    1. Medir násio-ínio e marcar Fpz, Fz, Cz, Pz, Oz (10/20/20/20/20/10 %).
    2. Medir pré-auricular a pré-auricular passando por Cz e marcar T7, C3, Cz, C4, T8.
    3. Medir a circunferência e marcar Fp1/Fp2, F7/F8, T7/T8, P7/P8, O1/O2.
    4. Marcar F3/F4 e P3/P4 nos pontos médios.
    5. Fixar com pasta (rotina) ou **colódio** (monitoramento prolongado).
    Ver [Sistema 10-20](sistema-10-20.md).

## 5. Preparo da pele e aplicação do gel

- Afastar o cabelo com a ponta romba da seringa ou de um cotonete. Limpar suavemente a pele com álcool (em eletrodos de copo) ou com gel abrasivo **leve**.
- Injetar gel **suficiente para contato, sem excesso** (evitar pontes entre eletrodos vizinhos).
- Movimentos circulares suaves com a ponta romba reduzem a impedância.
- Esperar alguns minutos: a impedância cai com a hidratação da pele.

!!! danger "Cuidados"
    - Não abradir pele lesada, com dermatite ou feridas.
    - Atenção a pacientes com **plaquetopenia**, anticoagulação ou fragilidade cutânea (neonatos, idosos).
    - Eletrodos descartáveis e protocolos especiais em suspeita de **doença priônica** ou infecções transmissíveis.

## 6. Impedância

- **Alvo**: < 5 kΩ (passivos/clínico), < 10 kΩ aceitável em pesquisa, < 25–50 kΩ (ativos), conforme o fabricante.
- **Equilíbrio**: valores semelhantes entre eletrodos, principalmente entre referência e terra.
- **Referência e terra** com a menor impedância possível: um problema neles afeta **todos** os canais.
- Anote as impedâncias iniciais e finais (BIDS: coluna `impedance` em `_electrodes.tsv`).

## 7. Inspeção do sinal antes de gravar

Peça ao participante e observe:

| Manobra | O que deve aparecer | Se não aparecer |
|---|---|---|
| **Piscar** 3× | Deflexões amplas em Fp1/Fp2 (e F7/F8), simétricas | Eletrodo frontal ruim ou trocado |
| **Olhar para esquerda/direita** | Ondas em degrau de polaridade oposta em F7/F8 | Ver posicionamento dos eletrodos laterais |
| **Apertar os dentes** | EMG intenso em temporais (T7/T8, F7/F8) | — |
| **Fechar os olhos (repouso)** | **Alfa posterior** (O1/O2) em segundos | Verificar O1/O2; participante pode ter alfa de baixa voltagem |
| **Relaxar** | Sinal estável, sem 50/60 Hz dominante | Rever impedância, terra, cabos |

Configure a visualização com sensibilidade de ~7–10 µV/mm e 30 mm/s (ou janela de 10 s) para julgar a qualidade.

## 8. Registro

### EEG clínico de rotina (IFCN/ILAE, ACNS)

| Etapa | Duração | Observações |
|---|---|---|
| Vigília de repouso, olhos fechados | ≥ 20 min de registro útil (total) | Aberturas oculares periódicas (testar reatividade) |
| **Abertura/fechamento ocular** | várias vezes | Reatividade do alfa |
| **Hiperventilação** | 3 min (+ ≥ 1 min de recuperação) | ~20 respirações profundas/min; contraindicações (ver [Epilepsia](../01-neurociencia/epilepsia.md#contraindicacoes-a-hiperventilacao)) |
| **Estimulação luminosa intermitente (ELI)** | 1–30 Hz (protocolo europeu: 1, 2, 8, 10, 15, 18, 20, 25, 40, 50, 60 Hz), trens de ~5–10 s com olhos abertos, fechando e fechados | Lâmpada a 30 cm; interromper se houver resposta fotoparoxística generalizada (Kasteleijn-Nolst [Trenité et al., 2012](https://doi.org/10.1111/j.1528-1167.2011.03319.x)) |
| **Sono** (quando possível) | — | Aumenta o rendimento para descargas |
| Canais adicionais | ECG obrigatório; EMG/EOG/respiração quando indicado | — |

### Pesquisa

- **Repouso**: tipicamente 2–5 min de olhos abertos + 2–5 min de olhos fechados (ordem contrabalanceada).
- **Tarefa**: pausas a cada 5–10 min para reduzir fadiga e piscadas; ensaios suficientes por condição (ver [ERPs](../01-neurociencia/potenciais-evocados.md)).
- **Instruções**: fixar o olhar num ponto, piscar nos intervalos indicados, relaxar ombros e mandíbula, evitar falar e mover-se.
- **Marcadores**: início/fim de blocos, cada estímulo e resposta, pausas e eventos inesperados.

### Anotações durante o registro

Anote **com horário**: tosse, movimento, sonolência, choro, entrada de pessoas, mudança de iluminação, eventos clínicos (crise, mioclonia, ausência, desconforto), ajustes de eletrodos, medicação administrada. No arquivo digital use **anotações** (BIDS: `_events.tsv`; ver [Eventos e anotações](../03-dados/eventos-anotacoes-epochs.md)).

## 9. Final do registro

- [ ] Medir **impedâncias finais**.
- [ ] Registrar breve repouso final (opcional: comparar a deriva).
- [ ] Questionário pós-sessão (sonolência, desconforto, estratégias usadas na tarefa).
- [ ] Salvar arquivos e fazer **backup imediato** (duas cópias, uma fora do computador de aquisição).

## 10. Pós-coleta

- Remover gel com água morna e xampu. Colódio sai com acetona ou removedor próprio, em ambiente ventilado.
- **Limpeza das toucas e eletrodos** conforme o fabricante (desinfetantes compatíveis; nunca deixar Ag/AgCl de molho em produtos inadequados).
- **Converter para BIDS** no mesmo dia, com metadados completos. Ver [Conversão e validação](../03-dados/conversao-validacao.md).

## Checklist imprimível

??? example "Checklist completo de coleta (copiar/imprimir)"
    **Antes**
    - [ ] Orientações enviadas ao participante
    - [ ] Equipamento carregado/testado; software configurado (fs, canais, filtros largos)
    - [ ] Sincronização de triggers testada (fotodiodo)
    - [ ] Materiais: touca(s), gel, seringas, abrasivo, fita, álcool, toalhas

    **Participante**
    - [ ] Consentimento / identificação / ID de pesquisa (pseudônimo)
    - [ ] Lateralidade, medicação (dose e horário), sono, cafeína
    - [ ] Circunferência: ____ cm · Touca: ____ · Násio-ínio: ____ cm

    **Montagem**
    - [ ] Cz centrado (násio-ínio e pré-auricular)
    - [ ] Referência e terra: impedância ____ / ____ kΩ
    - [ ] Todos os canais < ____ kΩ · canais problemáticos: ________
    - [ ] Canais auxiliares (EOG/ECG/EMG) posicionados

    **Verificação do sinal**
    - [ ] Piscadas · [ ] Sacadas · [ ] EMG · [ ] Alfa de olhos fechados · [ ] Pouco 50/60 Hz

    **Registro**
    - [ ] Repouso OA/OF · [ ] Tarefas/ativações · [ ] Marcadores conferidos
    - [ ] Intercorrências anotadas com horário

    **Final**
    - [ ] Impedâncias finais · [ ] Backup em 2 locais · [ ] Conversão BIDS agendada

## Referências

1. Peltola ME, Leitinger M, Halford JJ, et al. Routine and sleep EEG: minimum recording standards of the International Federation of Clinical Neurophysiology and the International League Against Epilepsy. *Epilepsia*. 2023;64(3):602–618. [doi:10.1111/epi.17448](https://doi.org/10.1111/epi.17448)
2. Sinha SR, Sullivan L, Sabau D, et al. American Clinical Neurophysiology Society Guideline 1: minimum technical requirements for performing clinical electroencephalography. *J Clin Neurophysiol*. 2016;33(4):303–307. [doi:10.1097/WNP.0000000000000308](https://doi.org/10.1097/WNP.0000000000000308)
3. Kasteleijn-Nolst Trenité D, Rubboli G, Hirsch E, et al. Methodology of photic stimulation revisited: updated European algorithm for visual stimulation in the EEG laboratory. *Epilepsia*. 2012;53(1):16–24. [doi:10.1111/j.1528-1167.2011.03319.x](https://doi.org/10.1111/j.1528-1167.2011.03319.x)
4. Keil A, Debener S, Gratton G, et al. Committee report: publication guidelines and recommendations for studies using electroencephalography and magnetoencephalography. *Psychophysiology*. 2014;51(1):1–21. [doi:10.1111/psyp.12147](https://doi.org/10.1111/psyp.12147)
5. Kappenman ES, Luck SJ. The effects of electrode impedance on data quality and statistical significance in ERP recordings. *Psychophysiology*. 2010;47(5):888–904. [doi:10.1111/j.1469-8986.2010.01009.x](https://doi.org/10.1111/j.1469-8986.2010.01009.x)
6. Luck SJ. *An Introduction to the Event-Related Potential Technique*. 2nd ed. MIT Press; 2014 (cap. 5, "Basic principles of ERP recording"). ISBN 978-0-262-52585-5.
7. Oldfield RC. The assessment and analysis of handedness: the Edinburgh inventory. *Neuropsychologia*. 1971;9(1):97–113. [doi:10.1016/0028-3932(71)90067-4](https://doi.org/10.1016/0028-3932(71)90067-4)
