<!-- ARQUIVO GERADO AUTOMATICAMENTE por scripts/gerar_tabelas.py — não edite à mão. -->

*Gerado do schema oficial BIDS 1.11.2 (schema 2.0.1).*


#### EEGCoordsystemGeneral

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `IntendedFor` | <span class="badge opt">OPCIONAL</span> | array ou string | The paths to files for which the associated file is intended to be used. Contains one or more [BIDS URIs](https://bids-specification.readthedocs.io/en/stable/common-principles/#bids-uri). Using forward-slash separated paths relative to the participant subdirectory is [DEPRECATED](https://bids-specification.readthedocs.io/en/stable/common-principles/#definitions). |

#### EEGCoordsystemPositions

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `EEGCoordinateSystem` | <span class="badge req">OBRIGATÓRIO</span> | string<br>valores: `CTF`, `ElektaNeuromag`, `NeuromagElektaMEGIN`, `4DBti`, `KitYokogawa`, `ChietiItab`, `Other`, `CapTrak`, `EEGLAB`, `EEGLAB-HJ`, `ICBM452AirSpace`, `ICBM452Warp5Space` | Defines the coordinate system for the EEG sensors. See the [Coordinate Systems Appendix](https://bids-specification.readthedocs.io/en/stable/appendices/coordinate-systems/) for a list of restricted keywords for coordinate systems. If `"Other"`, provide definition of the coordinate system in `EEGCoordinateSystemDescription`. |
| `EEGCoordinateUnits` | <span class="badge req">OBRIGATÓRIO</span> | string<br>valores: `m`, `mm`, `cm`, `n/a` | Units of the coordinates of `EEGCoordinateSystem`. |
| `EEGCoordinateSystemDescription` | <span class="badge rec">RECOMENDADO</span> | string | **(required if `EEGCoordinateSystem` is `"Other"`)** Free-form text description of the coordinate system. May also include a link to a documentation page or paper describing the system in greater detail. |

#### EEGCoordsystemOther

Aplica-se quando: `"EEGCoordinateSystem" in json` e `json.EEGCoordinateSystem == "Other"`

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `EEGCoordinateSystemDescription` | <span class="badge req">OBRIGATÓRIO</span> | string | Free-form text description of the coordinate system. May also include a link to a documentation page or paper describing the system in greater detail. |

#### EEGCoordsystemFiducials

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `FiducialsDescription` | <span class="badge opt">OPCIONAL</span> | string | Free-form text description of how the fiducials such as vitamin-E capsules were placed relative to anatomical landmarks, and how the position of the fiducials were measured (for example, `"both with Polhemus and with T1w MRI"`). |
| `FiducialsCoordinates` | <span class="badge rec">RECOMENDADO</span> | object | Key-value pairs of the labels and 3-D digitized position of anatomical landmarks, interpreted following the `"FiducialsCoordinateSystem"` (for example, `{"NAS": [12.7,21.3,13.9], "LPA": [5.2,11.3,9.6], "RPA": [20.2,11.3,9.1]}`). Each array MUST contain three numeric values corresponding to x, y, and z axis of the coordinate system in that exact order. |
| `FiducialsCoordinateSystem` | <span class="badge rec">RECOMENDADO</span> | string<br>valores: `CTF`, `ElektaNeuromag`, `NeuromagElektaMEGIN`, `4DBti`, `KitYokogawa`, `ChietiItab`, `Other`, `CapTrak`, `EEGLAB`, `EEGLAB-HJ`, `ICBM452AirSpace`, `ICBM452Warp5Space` | Defines the coordinate system for the fiducials. Preferably the same as the `"EEGCoordinateSystem"`. See the [Coordinate Systems Appendix](https://bids-specification.readthedocs.io/en/stable/appendices/coordinate-systems/) for a list of restricted keywords for coordinate systems. If `"Other"`, provide definition of the coordinate system in `"FiducialsCoordinateSystemDescription"`. |
| `FiducialsCoordinateUnits` | <span class="badge rec">RECOMENDADO</span> | string<br>valores: `m`, `mm`, `cm`, `n/a` | Units in which the coordinates that are listed in the field `"FiducialsCoordinateSystem"` are represented. |
| `FiducialsCoordinateSystemDescription` | <span class="badge rec">RECOMENDADO</span> | string | **(required if `FiducialsCoordinateSystem` is `"Other"`)** Free-form text description of the coordinate system. May also include a link to a documentation page or paper describing the system in greater detail. |

#### EEGCoordsystemOtherFiducialCoordinateSystem

Aplica-se quando: `json.FiducialsCoordinateSystem == "Other"`

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `FiducialsCoordinateSystemDescription` | <span class="badge req">OBRIGATÓRIO</span> | string | Free-form text description of the coordinate system. May also include a link to a documentation page or paper describing the system in greater detail. |

#### EEGCoordsystemLandmark

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `AnatomicalLandmarkCoordinates` | <span class="badge rec">RECOMENDADO</span> | object | Key-value pairs of the labels and 3-D digitized locations of anatomical landmarks, interpreted following the `"AnatomicalLandmarkCoordinateSystem"` (for example, `{"NAS": [12.7,21.3,13.9], "LPA": [5.2,11.3,9.6], "RPA": [20.2,11.3,9.1]}`. Each array MUST contain three numeric values corresponding to x, y, and z axis of the coordinate system in that exact order. |
| `AnatomicalLandmarkCoordinateSystem` | <span class="badge rec">RECOMENDADO</span> | string<br>valores: `CTF`, `ElektaNeuromag`, `NeuromagElektaMEGIN`, `4DBti`, `KitYokogawa`, `ChietiItab`, `Other`, `CapTrak`, `EEGLAB`, `EEGLAB-HJ`, `ICBM452AirSpace`, `ICBM452Warp5Space` | Defines the coordinate system for the anatomical landmarks. See the [Coordinate Systems Appendix](https://bids-specification.readthedocs.io/en/stable/appendices/coordinate-systems/) for a list of restricted keywords for coordinate systems. If `"Other"`, provide definition of the coordinate system in `"AnatomicalLandmarkCoordinateSystemDescription"`. |
| `AnatomicalLandmarkCoordinateUnits` | <span class="badge rec">RECOMENDADO</span> | string<br>valores: `m`, `mm`, `cm`, `n/a` | Units of the coordinates of `"AnatomicalLandmarkCoordinateSystem"`. |

#### EEGCoordsystemLandmarkDescriptionRec

Aplica-se quando: `json.AnatomicalLandmarkCoordinateSystem != "Other"`

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `AnatomicalLandmarkCoordinateSystemDescription` | <span class="badge rec">RECOMENDADO</span> | string | **(required if `AnatomicalLandmarkCoordinateSystem` is `"Other"`)** Free-form text description of the coordinate system. May also include a link to a documentation page or paper describing the system in greater detail. |

#### EEGCoordsystemLandmarkDescriptionReq

Aplica-se quando: `json.AnatomicalLandmarkCoordinateSystem == "Other"`

| Campo | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `AnatomicalLandmarkCoordinateSystemDescription` | <span class="badge req">OBRIGATÓRIO</span> | string | Free-form text description of the coordinate system. May also include a link to a documentation page or paper describing the system in greater detail. |
