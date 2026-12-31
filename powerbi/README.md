# Power BI · cómo usar estos datos / how to use this data

**Proyecto demo de Ayokunle Ademola-John – no es un contrato con un cliente · Demo project by Ayokunle Ademola-John – not a client contract**

## Español

Los CSV de `output/tables/` y `data/processed/` están preparados para cargarse en Power BI Desktop (Obtener datos → Texto/CSV).

| Fichero | Contenido | Uso sugerido |
|---|---|---|
| `output/tables/volumen_turistas_negocios.csv` | Turistas y turistas de negocios por ámbito y año, enero–octubre y año completo, con variación interanual | Tarjetas KPI y columnas agrupadas por año |
| `output/tables/serie_mensual_turistas.csv` | Turistas por mes, País Vasco y Comunitat Valenciana | Gráfico de líneas con eje de fecha |
| `output/tables/perfil_*.csv` | Perfil del turista (motivo, país de residencia, alojamiento, duración, acceso, paquete) por año | Barras 100 % apiladas o segmentadores por año |
| `output/tables/gasto_egatur_ene_oct.csv` | Gasto total, gasto medio por persona y diario, estancia media, por motivo | Tarjetas y líneas por año |
| `data/processed/*.csv.gz` (descomprimir antes / unzip first) | Microdatos limpios y codificados con su factor de elevación | Modelo de datos para cruces propios |

Pasos sugeridos:

1. Carga los CSV y, en Power Query, comprueba tipos (año y mes como números enteros).
2. Crea una tabla de calendario o usa `year` y `month` para el eje temporal.
3. Medidas de ejemplo:
   - `Turistas = SUM(serie_mensual_turistas[Factor])`
   - `Turistas año anterior = CALCULATE([Turistas], SAMEPERIODLASTYEAR('Calendario'[Fecha]))`
   - `Variación interanual % = DIVIDE([Turistas] - [Turistas año anterior], [Turistas año anterior])`
4. Añade segmentadores de ámbito (destino), año y motivo.
5. Mantén visible la fuente: "Fuente: INE, microdatos FRONTUR/EGATUR".

No se incluye un archivo .pbix porque Power BI Desktop solo funciona en Windows; los CSV permiten reproducir el panel.

## English

The CSVs in `output/tables/` and `data/processed/` are ready to load into Power BI Desktop (Get data → Text/CSV).

| File | Content | Suggested use |
|---|---|---|
| `output/tables/volumen_turistas_negocios.csv` | Tourists and business tourists by area and year, January–October and full year, with year-on-year change | KPI cards and clustered columns by year |
| `output/tables/serie_mensual_turistas.csv` | Tourists per month, Basque Country and Valencian Community | Line chart with a date axis |
| `output/tables/perfil_*.csv` | Tourist profile (purpose, country of residence, accommodation, length of stay, access, package) by year | 100% stacked bars or year slicers |
| `output/tables/gasto_egatur_ene_oct.csv` | Total spend, average spend per person and per day, average stay, by purpose | Cards and lines by year |
| `data/processed/*.csv.gz` (descomprimir antes / unzip first) | Cleaned, coded microdata with raising factors | Data model for your own cross-tabulations |

Suggested steps:

1. Load the CSVs and, in Power Query, check data types (year and month as whole numbers).
2. Create a calendar table or use `year` and `month` for the time axis.
3. Example measures:
   - `Tourists = SUM(serie_mensual_turistas[Factor])`
   - `Tourists previous year = CALCULATE([Tourists], SAMEPERIODLASTYEAR('Calendar'[Date]))`
   - `Year-on-year change % = DIVIDE([Tourists] - [Tourists previous year], [Tourists previous year])`
4. Add slicers for area (destination), year and purpose.
5. Keep the source visible: "Source: INE, FRONTUR/EGATUR microdata".

No .pbix file is included because Power BI Desktop only runs on Windows; the CSVs let you rebuild the dashboard.
