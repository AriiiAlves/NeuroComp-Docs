<!-- ARQUIVO GERADO AUTOMATICAMENTE por scripts/gerar_tabelas.py — não edite à mão. -->

*Gerado do schema oficial BIDS 1.11.2 (schema 2.0.1).*

| Coluna | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `session_id` | <span class="badge req">OBRIGATÓRIO</span> | string | A session identifier of the form `ses-<label>`, matching a session found in the dataset. |
| `acq_time` | <span class="badge opt">OPCIONAL</span> | string | The moment the acquisition of the first data point in this session started. Datetime format and their deidentification are described in [Units](https://bids-specification.readthedocs.io/en/stable/common-principles/#units). |
| `pathology` | <span class="badge rec">RECOMENDADO</span> |  | String value describing the pathology of the sample or type of control. When different from `healthy`, pathology SHOULD be specified. The pathology may be specified in either `samples.tsv` or `sessions.tsv`, depending on whether the pathology changes over time. |
| `HED` | <span class="badge opt">OPCIONAL</span> | string | Hierarchical Event Descriptor (HED) tags. See the [HED Appendix](https://bids-specification.readthedocs.io/en/stable/appendices/hed/) for details. |
