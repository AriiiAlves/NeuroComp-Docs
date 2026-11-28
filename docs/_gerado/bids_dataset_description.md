<!-- ARQUIVO GERADO AUTOMATICAMENTE por scripts/gerar_tabelas.py — não edite à mão. -->

*Gerado do schema oficial BIDS 1.11.2 (schema 2.0.1).*


#### dataset_description

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `Name` | <span class="badge req">OBRIGATÓRIO</span> | string | Name of the dataset. |
| `BIDSVersion` | <span class="badge req">OBRIGATÓRIO</span> | string | The version of the BIDS standard that was used. |
| `HEDVersion` | <span class="badge rec">RECOMENDADO</span> | array ou string | If HED tags are used: The version of the HED schema used to validate HED tags for study. May include a single schema or a base schema and one or more library schema. |
| `DatasetLinks` | <span class="badge opt">OPCIONAL</span> | object | **(required if [BIDS URIs](https://bids-specification.readthedocs.io/en/stable/common-principles/#bids-uri) are used)** Used to map a given `<dataset-name>` from a [BIDS URI](https://bids-specification.readthedocs.io/en/stable/common-principles/#bids-uri) of the form `bids:<dataset-name>:path/within/dataset` to a local or remote location. The `<dataset-name>`: `""` (an empty string) is a reserved keyword that MUST NOT be a key in `DatasetLinks` (example: `bids::path/within/dataset`). |
| `DatasetType` | <span class="badge rec">RECOMENDADO</span> | string<br>valores: `raw`, `derivative`, `study` | The interpretation of the dataset. For backwards compatibility, the default value is `"raw"`. |
| `License` | <span class="badge rec">RECOMENDADO</span> | string | The license for the dataset. The use of license name abbreviations is RECOMMENDED for specifying a license (see [Licenses](https://bids-specification.readthedocs.io/en/stable/appendices/licenses/)). The corresponding full license text MAY be specified in an additional `LICENSE` file. |
| `Authors` | <span class="badge opt">OPCIONAL</span> | array | **(recommended if `CITATION.cff` is not present)** List of contributors to the creation and/or curation of the dataset. |
| `Keywords` | <span class="badge opt">OPCIONAL</span> | array | A list of keywords that describe the content or subject matter of the dataset. These may be used to enhance the findability of the dataset on public archives. |
| `Acknowledgements` | <span class="badge opt">OPCIONAL</span> | string | Text acknowledging contributions of individuals or institutions beyond those listed in Authors or Funding. |
| `HowToAcknowledge` | <span class="badge opt">OPCIONAL</span> | string | Text containing instructions on how researchers using this dataset should acknowledge the original authors. This field can also be used to define a publication that should be cited in publications that use the dataset. |
| `Funding` | <span class="badge opt">OPCIONAL</span> | array | List of sources of funding (grant numbers). |
| `EthicsApprovals` | <span class="badge opt">OPCIONAL</span> | array | List of ethics committee approvals of the research protocols and/or protocol identifiers. |
| `ReferencesAndLinks` | <span class="badge opt">OPCIONAL</span> | array | List of references to publications that contain information on the dataset. A reference may be textual or a [URI](https://bids-specification.readthedocs.io/en/stable/common-principles/#uniform-resource-indicator). |
| `DatasetDOI` | <span class="badge opt">OPCIONAL</span> | string | The Digital Object Identifier of the dataset (not the corresponding paper). DOIs SHOULD be expressed as a valid [URI](https://bids-specification.readthedocs.io/en/stable/common-principles/#uniform-resource-indicator); bare DOIs such as `10.0.2.3/dfjj.10` are [DEPRECATED](https://bids-specification.readthedocs.io/en/stable/common-principles/#definitions). |
| `GeneratedBy` | <span class="badge rec">RECOMENDADO</span> | array | Used to specify provenance of the dataset. |
| `SourceDatasets` | <span class="badge rec">RECOMENDADO</span> | array | Used to specify the locations and relevant attributes of all source datasets (BIDS or not). Valid keys in each object include `"URL"`, `"DOI"` (see [URI](https://bids-specification.readthedocs.io/en/stable/common-principles/#uniform-resource-indicator)), and `"Version"` with [string](https://www.w3schools.com/js/js_json_datatypes.asp) values. |

#### dataset_authors

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `Authors` | <span class="badge rec">RECOMENDADO</span> | array | List of contributors to the creation and/or curation of the dataset. |

#### derivative_description

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `GeneratedBy` | <span class="badge req">OBRIGATÓRIO</span> | array | Used to specify provenance of the dataset. |
