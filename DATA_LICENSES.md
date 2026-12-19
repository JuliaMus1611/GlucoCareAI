# Data provenance and acknowledgments

## Compilation

Credit Beyza Cinar and Maria Maleshkova, [DiaData](https://github.com/Beyza-Cinar/DiaData), [Kaggle release 5](https://www.kaggle.com/datasets/beyzacinar22/diadata/versions/5), [earlier record](https://doi.org/10.24405/20048), [V3 record](https://doi.org/10.5281/zenodo.17285631). Record the compilation's [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) terms separately from each original source. Both inputs came through the compilation. Study links identify upstream sources and do not document direct access agreements.

REG used V1.1. HIPO used V3.0 raw. Processing included source removal (D1NAMO), identity checks, exclusions, chronological segmentation, windowing and outcome construction. Only aggregate findings appear here. All sources below contributed to both models except the final two, used by REG only.

## Jaeb public datasets

Credit each linked study group, its participants, investigators, coordinating centers and sponsors. See each dataset page for its specific citation, disclaimer and access terms.

Study group and data | Public record
---|---
CITY, CGM intervention in teens and young adults | [CITY](https://public.jaeb.org/dataset/565)
DCLP3, international closed-loop trial (DLCP3 in source labels) | [iDCL](https://public.jaeb.org/dataset/573)
PEDAP, closed-loop control in young children | [PEDAP](https://public.jaeb.org/dataset/599)
REPLACE-BG, glucose monitoring | [RBG](https://public.jaeb.org/dataset/546)
JDRF CGM randomized trial | [RT-CGM](https://public.jaeb.org/dataset/563)
SENCE, CGM in young children | [SENCE](https://public.jaeb.org/dataset/554)
Severe hypoglycemia in older adults with type 1 diabetes | [SHD](https://public.jaeb.org/dataset/537)
Wireless Innovation for Seniors With Diabetes Mellitus | [WISDM](https://public.jaeb.org/dataset/564)

Acknowledgments include the Jaeb Center for Health Research, Barbara Davis Center, Joslin Diabetes Center, T1D Exchange, University of Colorado and University of Virginia. The project authors alone are responsible for this analysis, its content and conclusions. No review, approval or endorsement by any study group, institution or sponsor is claimed.

## Other upstream datasets

The following records reference [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Verify the actual supplied revisions before redistribution.

* ictinnovaties-zorg, [Diabetes adolescents time series with heart rate](https://github.com/ictinnovaties-zorg/dataset-diabetes-adolescents-time-series-with-heart-rate) (DDATSHR). Exact upstream commit unconfirmed.
* J. Ignacio Hidalgo (2024), [HUPA-UCM Diabetes Dataset, v1](https://doi.org/10.17632/3hbcscwz44.1).
* REG only — Qinpei Zhao et al., [ShanghaiT1DM data, v3](https://doi.org/10.6084/m9.figshare.20444397.v3), [Chinese diabetes datasets for data-driven machine learning](https://doi.org/10.1038/s41597-023-01940-7). The DataCite record for v3 lists CC BY 4.0.
* REG only — Juan Francisco Gaitán Guerrero, José Luis López Ruiz, Carmen Martínez Cruz and Macarena Espinilla Estévez (2024), [T1GDUJA](https://doi.org/10.5281/zenodo.11284018), [catalog record](https://doi.org/10.5281/zenodo.10409759).

## Release boundaries

1. Original application code and documentation are available under the [MIT License](LICENSE). No upstream dataset license has been assigned to the code.
2. Withhold models and calibration files. Confirm the upstream versions, accepted access conditions, study-specific acknowledgment wording and applicability to derived weights. Absence of an express ban does not settle permission.
3. Review hosted inference independently, including noncommercial scope, platform terms and disclosure risk in the [model card](MODEL_CARD.md). Free access alone does not establish compliance. No data are redistributed.
