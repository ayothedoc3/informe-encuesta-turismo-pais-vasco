# Turismo internacional en el País Vasco, 2023–2026
## Informe de ejemplo de análisis de encuesta · enero–octubre de cada año

**Autor:** Ayokunle Ademola-John · **Fecha:** diciembre de 2026
**Fuentes:** Instituto Nacional de Estadística (INE), microdatos de FRONTUR (movimientos turísticos en frontera) y EGATUR (encuesta de gasto turístico), enero de 2023 a octubre de 2026. www.ine.es

> **Por qué este ejemplo.** Reproduce el tipo de trabajo que piden los informes sobre turismo y eventos: limpieza y codificación de encuestas, perfil del visitante, viajes de negocios, gasto e impacto económico, y comparación interanual. Los datos son microdatos oficiales de libre acceso; no proceden de ningún cliente.

## 1. Resumen ejecutivo

- **Más turistas internacionales en 2026.** Entre enero y octubre de 2026 el País Vasco recibió **2,06 millones** de turistas no residentes, un **10,2 %** respecto al mismo periodo de 2025. En la Comunitat Valenciana el aumento fue del +9,3 % y en el conjunto de España del +4,9 %.
- **Menos viajes de negocios.** Los turistas cuyo motivo principal fue "negocios" bajaron un **14,1 %** en el País Vasco, hasta unos 188.971, y su peso pasó del 11,8 % al 9,2 %. Aun así, esa cuota casi duplica la media nacional (4,9 %).
- **Más gasto.** El gasto total de los turistas internacionales en el País Vasco creció un **26,7 %**, hasta **2.329 millones de euros**, y el gasto medio por turista subió un 10,5 %, hasta 1.306 €.
- **Estancias algo más largas.** La estancia media pasó de 4,5 a 5,2 noches, mientras que el gasto medio diario bajó un 4,8 %.
- **Francia sigue siendo el principal mercado** (37,0 % de los turistas en enero–octubre de 2026). El hotel es el alojamiento mayoritario, aunque su peso bajó del 73,5 % al 68,9 %.

## 2. Datos y método

| Elemento | Detalle |
|---|---|
| FRONTUR | 46 ficheros mensuales; 3.024.759 registros de viajeros. Cada registro es un viajero encuestado con un factor de elevación. |
| EGATUR | 46 ficheros mensuales de viajes; 312.558 registros con gasto, pernoctaciones y factor de elevación. |
| Ámbito | Turistas no residentes (al menos una pernoctación) cuyo destino principal es el País Vasco. Comparación con la Comunitat Valenciana y España. |
| Periodo | Enero–octubre de 2023, 2024, 2025 y 2026, para comparar periodos equivalentes (2026 solo está disponible hasta octubre). |
| Limpieza | Revisión de duplicados (ninguno dentro de cada mes), pesos ausentes o nulos (ninguno) y país de residencia ausente (2 registros, codificados como "Sin dato"). |
| Codificación | Códigos numéricos traducidos a etiquetas según el diseño de registro publicado por el INE. |
| Cálculo | Totales = suma del factor de elevación. Gasto medio por persona = gasto total ponderado / turistas ponderados. Gasto medio diario = gasto total ponderado / pernoctaciones ponderadas. |
| Precisión | Son estimaciones muestrales. En el País Vasco, la muestra de enero–octubre es de unas 8.682 entrevistas de FRONTUR y 1.468 de EGATUR en 2026; las cifras de negocios se basan en muestras menores y deben leerse con cautela. |

## 3. Volumen de turistas internacionales

| Ámbito | 2023 | 2024 | 2025 | 2026 | Var. 2026/2025 |
|---|---|---|---|---|---|
| País Vasco | 1,73 | 1,89 | 1,87 | 2,06 | +10,2 % |
| Comunitat Valenciana | 9,11 | 10,57 | 10,94 | 11,95 | +9,3 % |
| España | 74,82 | 82,82 | 85,75 | 89,97 | +4,9 % |

*Millones de turistas no residentes, enero–octubre. Fuente: INE, microdatos FRONTUR. Elaboración propia.*

![Turistas internacionales, enero–octubre](../output/charts/01_turistas_ene_oct.png)

En años completos, el País Vasco recibió 2,00 millones de turistas internacionales en 2023, 2,15 millones en 2024 y 2,13 millones en 2025.

![Serie mensual](../output/charts/02_serie_mensual.png)

La serie mensual muestra una estacionalidad marcada, con máximos en verano. El País Vasco tiene picos menos extremos que la Comunitat Valenciana.

## 4. Perfil del turista (País Vasco, enero–octubre)

### 4.1 Motivo principal del viaje

| Categoría | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|
| Ocio y vacaciones | 72,8 % | 75,7 % | 74,6 % | 77,1 % |
| Negocios | 13,2 % | 10,0 % | 11,8 % | 9,2 % |
| Personal (salud, familia) | 7,5 % | 6,9 % | 7,1 % | 8,1 % |
| Estudios | 0,8 % | 1,7 % | 0,8 % | 0,9 % |
| Otros motivos | 5,8 % | 5,7 % | 5,8 % | 4,7 % |

*Porcentaje de turistas ponderado. Fuente: INE, microdatos FRONTUR. Elaboración propia.*

![Motivo del viaje](../output/charts/03_motivo_pais_vasco.png)

El ocio y las vacaciones ganan peso (72,8 % en 2023; 77,1 % en 2026), mientras que los negocios oscilan entre el 9,2 % y el 13,2 %.

### 4.2 País de residencia

| Categoría | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|
| Francia | 38,0 % | 42,8 % | 37,2 % | 37,0 % |
| Resto de Europa | 6,4 % | 6,2 % | 6,3 % | 9,4 % |
| Alemania | 6,8 % | 5,7 % | 9,8 % | 8,1 % |
| Reino Unido | 6,8 % | 6,1 % | 9,1 % | 7,3 % |
| Estados Unidos | 5,2 % | 3,7 % | 3,9 % | 5,5 % |
| Portugal | 5,2 % | 5,3 % | 4,0 % | 4,8 % |
| Italia | 3,2 % | 3,5 % | 5,4 % | 4,5 % |
| Países Bajos | 5,8 % | 8,0 % | 6,2 % | 4,2 % |
| Resto del mundo | 6,0 % | 4,6 % | 4,2 % | 4,0 % |
| América (sin EE. UU.) | 3,6 % | 3,6 % | 4,1 % | 3,7 % |
| Países nórdicos | 3,4 % | 3,4 % | 3,3 % | 3,2 % |
| Bélgica | 4,0 % | 3,9 % | 3,3 % | 3,2 % |
| Irlanda | 2,8 % | 1,8 % | 2,0 % | 2,6 % |
| Suiza | 2,6 % | 1,4 % | 1,3 % | 2,5 % |

![País de residencia](../output/charts/04_pais_residencia_pais_vasco.png)

Francia aporta más de un tercio de los turistas, muy por encima de su peso en el conjunto de España. Es coherente con la cercanía de la frontera y con que la carretera sea la principal vía de acceso.

### 4.3 Alojamiento, duración y acceso

| Categoría | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|
| Hoteles y similares | 75,4 % | 73,9 % | 73,5 % | 68,9 % |
| Vivienda de alquiler | 3,8 % | 5,1 % | 6,4 % | 7,9 % |
| Otro alojamiento no de mercado | 4,7 % | 5,2 % | 4,2 % | 7,5 % |
| Camping | 8,3 % | 8,1 % | 7,8 % | 7,2 % |
| Vivienda de familiares o amigos | 6,3 % | 6,2 % | 6,5 % | 7,1 % |
| Otro alojamiento de mercado | 0,1 % | 0,4 % | 0,5 % | 0,5 % |
| Casa rural | 0,7 % | 0,8 % | 0,5 % | 0,5 % |
| Vivienda en propiedad | 0,5 % | 0,3 % | 0,6 % | 0,5 % |
| Crucero | 0,1 % | 0,0 % | 0,0 % | 0,0 % |

| Categoría | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|
| 1 noche | 25,4 % | 25,4 % | 22,8 % | 20,1 % |
| 2-3 noches | 31,3 % | 31,3 % | 35,3 % | 35,2 % |
| 4-7 noches | 29,8 % | 30,1 % | 29,5 % | 30,9 % |
| 8-15 noches | 10,0 % | 10,1 % | 9,2 % | 10,0 % |
| Más de 15 noches | 3,5 % | 3,1 % | 3,2 % | 3,8 % |

| Categoría | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|
| Carretera | 54,6 % | 56,6 % | 51,4 % | 50,6 % |
| Aeropuerto | 44,2 % | 42,5 % | 47,1 % | 48,2 % |
| Puerto | 1,2 % | 0,8 % | 1,5 % | 1,2 % |
| Tren | 0,0 % | 0,1 % | 0,1 % | 0,0 % |

En 2026 baja el peso del hotel y suben la vivienda de alquiler y otros alojamientos no de mercado. Las estancias de una sola noche pasan del 25,4 % al 20,1 %.

## 5. Viajes de negocios

| Ámbito | Año | Turistas por negocios | Var. interanual | Cuota sobre el total | Muestra (entrevistas) |
|---|---|---|---|---|---|
| País Vasco | 2023 | 227.496 | – | 13,2 % | 1.188 |
| País Vasco | 2024 | 189.573 | −16,7 % | 10,0 % | 999 |
| País Vasco | 2025 | 220.022 | +16,1 % | 11,8 % | 1.158 |
| País Vasco | 2026 | 188.971 | −14,1 % | 9,2 % | 844 |
| Comunitat Valenciana | 2023 | 337.561 | – | 3,7 % | 2.666 |
| Comunitat Valenciana | 2024 | 408.271 | +20,9 % | 3,9 % | 2.559 |
| Comunitat Valenciana | 2025 | 381.351 | −6,6 % | 3,5 % | 2.474 |
| Comunitat Valenciana | 2026 | 454.270 | +19,1 % | 3,8 % | 2.615 |
| España | 2023 | 4.110.442 | – | 5,5 % | 30.504 |
| España | 2024 | 4.397.450 | +7,0 % | 5,3 % | 26.927 |
| España | 2025 | 4.271.444 | −2,9 % | 5,0 % | 26.918 |
| España | 2026 | 4.443.334 | +4,0 % | 4,9 % | 25.473 |

*Enero–octubre. Fuente: INE, microdatos FRONTUR. Elaboración propia.*

![Negocios](../output/charts/06_negocios_pais_vasco.png)

En el País Vasco los viajes de negocios suben y bajan de un año a otro. En la Comunitat Valenciana, en cambio, crecieron un 19,1 % en 2026.

### Gasto de los turistas de negocios (EGATUR, País Vasco)

| Año | Muestra negocios | Gasto medio por turista, negocios (€) | Estancia media, negocios (noches) | Gasto medio diario, negocios (€) | Gasto medio por turista, ocio (€) |
|---|---|---|---|---|---|
| 2023 | 222 | 1.418 | 3,9 | 360,5 | 1.026 |
| 2024 | 167 | 1.415 | 4,6 | 310,8 | 915 |
| 2025 | 162 | 1.285 | 3,3 | 388,1 | 1.116 |
| 2026 | 163 | 2.124 | 8,1 | 262,9 | 1.110 |

*Fuente: INE, microdatos EGATUR. Elaboración propia.*

En 2026 el gasto medio por turista de negocios sube con fuerza, pero la estancia media ponderada pasa a 8,1 noches por la influencia de unos pocos viajes muy largos. Con una muestra de unas 163 entrevistas, esta cifra es poco robusta y no debe usarse sola para sacar conclusiones.

## 6. Gasto turístico e impacto económico directo

| Ámbito | Año | Gasto total (M€) | Var. | Gasto medio por turista (€) | Gasto medio diario (€) | Estancia media (noches) |
|---|---|---|---|---|---|---|
| País Vasco | 2023 | 1.579,5 | – | 1.135 | 239,3 | 4,7 |
| País Vasco | 2024 | 1.600,5 | +1,3 % | 1.048 | 224,7 | 4,7 |
| País Vasco | 2025 | 1.838,2 | +14,9 % | 1.182 | 264,4 | 4,5 |
| País Vasco | 2026 | 2.329,1 | +26,7 % | 1.306 | 251,6 | 5,2 |
| Comunitat Valenciana | 2023 | 10.580,7 | – | 1.211 | 129,7 | 9,3 |
| Comunitat Valenciana | 2024 | 13.055,5 | +23,4 % | 1.276 | 135,0 | 9,4 |
| Comunitat Valenciana | 2025 | 13.879,4 | +6,3 % | 1.308 | 144,0 | 9,1 |
| Comunitat Valenciana | 2026 | 15.347,3 | +10,6 % | 1.324 | 143,1 | 9,3 |
| España | 2023 | 90.536,1 | – | 1.289 | 177,6 | 7,3 |
| España | 2024 | 107.104,9 | +18,3 % | 1.365 | 188,0 | 7,3 |
| España | 2025 | 115.277,4 | +7,6 % | 1.415 | 198,4 | 7,1 |
| España | 2026 | 123.689,9 | +7,3 % | 1.449 | 204,2 | 7,1 |

*Enero–octubre. Fuente: INE, microdatos EGATUR. Elaboración propia.*

![Gasto medio](../output/charts/05_gasto_medio.png)

El gasto total es una medida del impacto económico **directo** del turismo internacional en destino. No incluye efectos indirectos ni inducidos, que requerirían un modelo de impacto específico.

## 7. Limitaciones

- Los microdatos públicos no identifican municipios, por lo que el análisis es regional (País Vasco), no de Bilbao ciudad.
- "Negocios" es el motivo principal declarado; incluye, pero no aísla, congresos, ferias y reuniones.
- Los datos de 2026 llegan hasta octubre; por eso todas las comparaciones usan enero–octubre.
- Las estimaciones están sujetas a error de muestreo; el INE no se responsabiliza de los resultados obtenidos por terceros a partir de sus microdatos.

## 8. Reproducibilidad y Power BI

- `scripts/download_data.py` descarga los microdatos; `scripts/analysis.py` limpia, codifica, calcula las tablas y genera los gráficos. El mismo proceso está en `notebooks/analisis_encuesta.ipynb`.
- `data/processed/` contiene los microdatos limpios y codificados del País Vasco y la Comunitat Valenciana, y `output/tables/` las tablas agregadas, en CSV listos para cargar en Power BI o Excel.
- `powerbi/README.md` explica cómo montar un panel de Power BI con estos CSV.

<div class="pagebreak"></div>

# International tourism in the Basque Country 2023–2026
## Sample survey-analysis report · January–October of each year

**Author:** Ayokunle Ademola-John · **Date:** December 2026
**Sources:** Spanish National Statistics Institute (INE), microdata from FRONTUR (border tourism movements) and EGATUR (tourism expenditure survey), January 2023 to October 2026. www.ine.es

> **Why this sample.** It reproduces the kind of work that tourism and events reports ask for: survey cleaning and coding, visitor profile, business trips, spend and economic impact, and year-on-year comparison. The data are official, freely available microdata; they do not come from any client.

## 1. Executive summary

- **More international tourists in 2026.** Between January and October 2026 the Basque Country received **2.06 million** non-resident tourists, **+10.2%** on the same period of 2025. The increase was +9.3% in the Valencian Community and +4.9% in Spain as a whole.
- **Fewer business trips.** Tourists whose main purpose was "business" fell by **14.1%** in the Basque Country, to about 188,971, and their share fell from 11.8% to 9.2%. Even so, that share is almost twice the national average (4.9%).
- **Higher spend.** Total spending by international tourists in the Basque Country rose by **+26.7%**, to **€2,329 million**, and average spend per tourist rose by +10.5%, to €1,306.
- **Slightly longer stays.** The average stay went from 4.5 to 5.2 nights, while average daily spend fell by 4.8%.
- **France remains the main market** (37.0% of tourists in January–October 2026). Hotels are the main accommodation, although their share fell from 73.5% to 68.9%.

## 2. Data and method

| Item | Detail |
|---|---|
| FRONTUR | 46 monthly files; 3,024,759 traveller records. Each record is a surveyed traveller with a raising factor. |
| EGATUR | 46 monthly trip files; 312,558 records with spend, nights and a raising factor. |
| Scope | Non-resident tourists (at least one overnight stay) whose main destination is the Basque Country. Compared with the Valencian Community and Spain. |
| Period | January–October of 2023, 2024, 2025 and 2026, to compare like-for-like periods (2026 is only available up to October). |
| Cleaning | Checked duplicates (none within any month), missing or zero weights (none) and missing country of residence (2 records, coded "Sin dato"). |
| Coding | Numeric codes translated into labels using the record layout published by INE. |
| Calculation | Totals = sum of the raising factor. Average spend per person = weighted total spend / weighted tourists. Average daily spend = weighted total spend / weighted nights. |
| Precision | These are sample estimates. For the Basque Country, the January–October sample is about 8,682 FRONTUR interviews and 1,468 EGATUR interviews in 2026; business figures rest on smaller samples and should be read with caution. |

## 3. Volume of international tourists

| Area | 2023 | 2024 | 2025 | 2026 | Change 2026/2025 |
|---|---|---|---|---|---|
| País Vasco | 1.73 | 1.89 | 1.87 | 2.06 | +10.2% |
| Comunitat Valenciana | 9.11 | 10.57 | 10.94 | 11.95 | +9.3% |
| Spain | 74.82 | 82.82 | 85.75 | 89.97 | +4.9% |

*Million non-resident tourists, January–October. Source: INE, FRONTUR microdata. Own calculations.*

![International tourists, January–October](../output/charts/01_turistas_ene_oct.png)

For full years, the Basque Country received 2.00 million international tourists in 2023, 2.15 million in 2024 and 2.13 million in 2025.

![Monthly series](../output/charts/02_serie_mensual.png)

The monthly series shows marked seasonality, with peaks in summer. The Basque Country's peaks are less extreme than those of the Valencian Community.

## 4. Tourist profile (Basque Country, January–October)

### 4.1 Main purpose of the trip

| Category | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|
| Leisure and holidays | 72.8% | 75.7% | 74.6% | 77.1% |
| Business | 13.2% | 10.0% | 11.8% | 9.2% |
| Personal (health, family) | 7.5% | 6.9% | 7.1% | 8.1% |
| Studies | 0.8% | 1.7% | 0.8% | 0.9% |
| Other reasons | 5.8% | 5.7% | 5.8% | 4.7% |

*Weighted percentage of tourists. Source: INE, FRONTUR microdata. Own calculations.*

![Trip purpose](../output/charts/03_motivo_pais_vasco.png)

Leisure and holidays gain weight (72.8% in 2023; 77.1% in 2026), while business fluctuates between 9.2% and 13.2%.

### 4.2 Country of residence

| Category | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|
| France | 38.0% | 42.8% | 37.2% | 37.0% |
| Rest of Europe | 6.4% | 6.2% | 6.3% | 9.4% |
| Germany | 6.8% | 5.7% | 9.8% | 8.1% |
| United Kingdom | 6.8% | 6.1% | 9.1% | 7.3% |
| United States | 5.2% | 3.7% | 3.9% | 5.5% |
| Portugal | 5.2% | 5.3% | 4.0% | 4.8% |
| Italy | 3.2% | 3.5% | 5.4% | 4.5% |
| Netherlands | 5.8% | 8.0% | 6.2% | 4.2% |
| Rest of the world | 6.0% | 4.6% | 4.2% | 4.0% |
| Americas (excl. USA) | 3.6% | 3.6% | 4.1% | 3.7% |
| Nordic countries | 3.4% | 3.4% | 3.3% | 3.2% |
| Belgium | 4.0% | 3.9% | 3.3% | 3.2% |
| Ireland | 2.8% | 1.8% | 2.0% | 2.6% |
| Switzerland | 2.6% | 1.4% | 1.3% | 2.5% |

![Country of residence](../output/charts/04_pais_residencia_pais_vasco.png)

France accounts for more than a third of tourists, far above its share in Spain as a whole. This fits with the nearby border and with road being the main mode of access.

### 4.3 Accommodation, length of stay and access

| Category | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|
| Hotels and similar | 75.4% | 73.9% | 73.5% | 68.9% |
| Rented dwelling | 3.8% | 5.1% | 6.4% | 7.9% |
| Other non-market accommodation | 4.7% | 5.2% | 4.2% | 7.5% |
| Campsite | 8.3% | 8.1% | 7.8% | 7.2% |
| Family or friends' dwelling | 6.3% | 6.2% | 6.5% | 7.1% |
| Other market accommodation | 0.1% | 0.4% | 0.5% | 0.5% |
| Rural house | 0.7% | 0.8% | 0.5% | 0.5% |
| Owned dwelling | 0.5% | 0.3% | 0.6% | 0.5% |
| Cruise | 0.1% | 0.0% | 0.0% | 0.0% |

| Category | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|
| 1 night | 25.4% | 25.4% | 22.8% | 20.1% |
| 2–3 nights | 31.3% | 31.3% | 35.3% | 35.2% |
| 4–7 nights | 29.8% | 30.1% | 29.5% | 30.9% |
| 8–15 nights | 10.0% | 10.1% | 9.2% | 10.0% |
| More than 15 nights | 3.5% | 3.1% | 3.2% | 3.8% |

| Category | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|
| Road | 54.6% | 56.6% | 51.4% | 50.6% |
| Airport | 44.2% | 42.5% | 47.1% | 48.2% |
| Port | 1.2% | 0.8% | 1.5% | 1.2% |
| Train | 0.0% | 0.1% | 0.1% | 0.0% |

In 2026 the hotel share falls while rented dwellings and other non-market accommodation rise. One-night stays fall from 25.4% to 20.1%.

## 5. Business trips

| Area | Year | Business tourists | Year-on-year change | Share of total | Sample (interviews) |
|---|---|---|---|---|---|
| País Vasco | 2023 | 227,496 | – | 13.2% | 1,188 |
| País Vasco | 2024 | 189,573 | −16.7% | 10.0% | 999 |
| País Vasco | 2025 | 220,022 | +16.1% | 11.8% | 1,158 |
| País Vasco | 2026 | 188,971 | −14.1% | 9.2% | 844 |
| Comunitat Valenciana | 2023 | 337,561 | – | 3.7% | 2,666 |
| Comunitat Valenciana | 2024 | 408,271 | +20.9% | 3.9% | 2,559 |
| Comunitat Valenciana | 2025 | 381,351 | −6.6% | 3.5% | 2,474 |
| Comunitat Valenciana | 2026 | 454,270 | +19.1% | 3.8% | 2,615 |
| Spain | 2023 | 4,110,442 | – | 5.5% | 30,504 |
| Spain | 2024 | 4,397,450 | +7.0% | 5.3% | 26,927 |
| Spain | 2025 | 4,271,444 | −2.9% | 5.0% | 26,918 |
| Spain | 2026 | 4,443,334 | +4.0% | 4.9% | 25,473 |

*January–October. Source: INE, FRONTUR microdata. Own calculations.*

![Business](../output/charts/06_negocios_pais_vasco.png)

In the Basque Country business trips rise and fall from year to year. In the Valencian Community, by contrast, they grew by 19.1% in 2026.

### Spending by business tourists (EGATUR, Basque Country)

| Year | Business sample | Average spend per business tourist (€) | Average stay, business (nights) | Average daily spend, business (€) | Average spend per leisure tourist (€) |
|---|---|---|---|---|---|
| 2023 | 222 | 1,418 | 3.9 | 360.5 | 1,026 |
| 2024 | 167 | 1,415 | 4.6 | 310.8 | 915 |
| 2025 | 162 | 1,285 | 3.3 | 388.1 | 1,116 |
| 2026 | 163 | 2,124 | 8.1 | 262.9 | 1,110 |

*Source: INE, EGATUR microdata. Own calculations.*

In 2026 average spend per business tourist rises sharply, but the weighted average stay rises to 8.1 nights because of a few very long trips. With a sample of about 163 interviews, this figure is not robust and should not be used on its own to draw conclusions.

## 6. Tourism spend and direct economic impact

| Area | Year | Total spend (€ million) | Change | Average spend per tourist (€) | Average daily spend (€) | Average stay (nights) |
|---|---|---|---|---|---|---|
| País Vasco | 2023 | 1,579.5 | – | 1,135 | 239.3 | 4.7 |
| País Vasco | 2024 | 1,600.5 | +1.3% | 1,048 | 224.7 | 4.7 |
| País Vasco | 2025 | 1,838.2 | +14.9% | 1,182 | 264.4 | 4.5 |
| País Vasco | 2026 | 2,329.1 | +26.7% | 1,306 | 251.6 | 5.2 |
| Comunitat Valenciana | 2023 | 10,580.7 | – | 1,211 | 129.7 | 9.3 |
| Comunitat Valenciana | 2024 | 13,055.5 | +23.4% | 1,276 | 135.0 | 9.4 |
| Comunitat Valenciana | 2025 | 13,879.4 | +6.3% | 1,308 | 144.0 | 9.1 |
| Comunitat Valenciana | 2026 | 15,347.3 | +10.6% | 1,324 | 143.1 | 9.3 |
| Spain | 2023 | 90,536.1 | – | 1,289 | 177.6 | 7.3 |
| Spain | 2024 | 107,104.9 | +18.3% | 1,365 | 188.0 | 7.3 |
| Spain | 2025 | 115,277.4 | +7.6% | 1,415 | 198.4 | 7.1 |
| Spain | 2026 | 123,689.9 | +7.3% | 1,449 | 204.2 | 7.1 |

*January–October. Source: INE, EGATUR microdata. Own calculations.*

![Average spend](../output/charts/05_gasto_medio.png)

Total spend measures the **direct** economic impact of international tourism at the destination. It does not include indirect or induced effects, which would need a dedicated impact model.

## 7. Limitations

- The public microdata do not identify municipalities, so the analysis is regional (Basque Country), not for the city of Bilbao.
- "Business" is the declared main purpose; it includes, but does not isolate, congresses, trade fairs and meetings.
- 2026 data run to October, so every comparison uses January–October.
- Estimates are subject to sampling error; INE is not responsible for results obtained by third parties from its microdata.

## 8. Reproducibility and Power BI

- `scripts/download_data.py` downloads the microdata; `scripts/analysis.py` cleans, codes and calculates the tables and charts. The same process is in `notebooks/analisis_encuesta.ipynb`.
- `data/processed/` holds the cleaned, coded microdata for the Basque Country and the Valencian Community, and `output/tables/` the aggregated tables, as CSVs ready to load into Power BI or Excel.
- `powerbi/README.md` explains how to build a Power BI dashboard from these CSVs.
