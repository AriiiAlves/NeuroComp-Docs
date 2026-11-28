<!-- ARQUIVO GERADO AUTOMATICAMENTE por scripts/gerar_tabelas.py — não edite à mão. -->

*Gerado do schema oficial BIDS 1.11.2 (schema 2.0.1).*

| Coluna | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `participant_id` | <span class="badge req">OBRIGATÓRIO</span> | string | A participant identifier of the form `sub-<label>`, matching a participant entity found in the dataset. |
| `species` | <span class="badge rec">RECOMENDADO</span> |  | The `species` column SHOULD be a binomial species name from the [NCBI Taxonomy](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi) (for example, `homo sapiens`, `mus musculus`, `rattus norvegicus`). For backwards compatibility, if `species` is absent, the participant is assumed to be `homo sapiens`. |
| `age` | <span class="badge rec">RECOMENDADO</span> |  | Numeric value (float or integer value). By default expressed using "year" as the unit. Other possible "Units" are described in [Units](https://bids-specification.readthedocs.io/en/stable/common-principles/#units). For privacy purposes, participant ages should be capped at 89 years. Using "89+" for ages above 88 is DEPRECATED. |
| `sex` | <span class="badge rec">RECOMENDADO</span> |  | String value indicating phenotypical sex, one of "male", "female", "other". For "male", use one of these values: `male`, `m`, `M`, `MALE`, `Male`. For "female", use one of these values: `female`, `f`, `F`, `FEMALE`, `Female`. For "other", use one of these values: `other`, `o`, `O`, `OTHER`, `Other`. |
| `handedness` | <span class="badge rec">RECOMENDADO</span> |  | String value indicating one of "left", "right", "ambidextrous". For "left", use one of these values: `left`, `l`, `L`, `LEFT`, `Left`. For "right", use one of these values: `right`, `r`, `R`, `RIGHT`, `Right`. For "ambidextrous", use one of these values: `ambidextrous`, `a`, `A`, `AMBIDEXTROUS`, `Ambidextrous`. |
| `strain` | <span class="badge rec">RECOMENDADO</span> |  | For species different from `homo sapiens`, string value indicating the strain of the species, for example: `C57BL/6J`. |
| `strain_rrid` | <span class="badge rec">RECOMENDADO</span> | string | For species different from `homo sapiens`, research resource identifier ([RRID](https://rrid.site/data/source/nlx_154697-1/search)) of the strain of the species, for example: `RRID:IMSR_JAX:000664`. |
| `HED` | <span class="badge opt">OPCIONAL</span> | string | Hierarchical Event Descriptor (HED) tags. See the [HED Appendix](https://bids-specification.readthedocs.io/en/stable/appendices/hed/) for details. |
