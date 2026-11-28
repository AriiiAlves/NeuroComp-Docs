<!-- ARQUIVO GERADO AUTOMATICAMENTE por scripts/gerar_tabelas.py — não edite à mão. -->

*Gerado do schema oficial BIDS 1.11.2 (schema 2.0.1).*

| Coluna | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `filename` | <span class="badge req">OBRIGATÓRIO</span> | string | Relative paths to files. |
| `acq_time` | <span class="badge opt">OPCIONAL</span> | string | The moment the acquisition of the data that resulted in this file started, analogous to the DICOM [Acquisition Time](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.10.html) attribute ([DICOM Tag (0008,0032)](https://www.dicomlookup.com/dicomtags/(0008,0032))). Furthermore, if this value is provided, the acquisition times of all files from the same recording MUST be identical. Datetime format and their deidentification are described in [Units](https://bids-specification.readthedocs.io/en/stable/common-principles/#units). |
| `HED` | <span class="badge opt">OPCIONAL</span> | string | Hierarchical Event Descriptor (HED) tags. See the [HED Appendix](https://bids-specification.readthedocs.io/en/stable/appendices/hed/) for details. |
