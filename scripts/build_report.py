#!/usr/bin/env python3
"""Genera el informe bilingüe (Markdown) a partir de las tablas de output/tables.
Builds the bilingual report (Markdown) from the tables in output/tables."""
import os
import pandas as pd

ROOT = os.path.join(os.path.dirname(__file__), "..")
TAB = os.path.join(ROOT, "output", "tables")

vol = pd.read_csv(os.path.join(TAB, "volumen_turistas_negocios.csv"))
sp = pd.read_csv(os.path.join(TAB, "gasto_egatur_ene_oct.csv"))

def es_num(x, d=1):
    s = f"{x:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

def en_num(x, d=1):
    return f"{x:,.{d}f}"

def es_pct(x, d=1, sign=False):
    if pd.isna(x):
        return "–"
    s = es_num(x, d)
    if sign and x > 0:
        s = "+" + s
    return s.replace("-", "−") + " %"

def en_pct(x, d=1, sign=False):
    if pd.isna(x):
        return "–"
    s = en_num(x, d)
    if sign and x > 0:
        s = "+" + s
    return s.replace("-", "−") + "%"

def v(region, year, col):
    return float(vol[(vol.region == region) & (vol.year == year)][col].iloc[0])

def g(region, year, col):
    return float(sp[(sp.region == region) & (sp.year == year)][col].iloc[0])

def prof(region, col):
    fn = f"perfil_{region.replace(' ', '_').replace('í', 'i')}_{col}.csv"
    return pd.read_csv(os.path.join(TAB, fn)).set_index(col)

EN_LABELS = {
    "Ocio y vacaciones": "Leisure and holidays", "Negocios": "Business", "Estudios": "Studies",
    "Personal (salud, familia)": "Personal (health, family)", "Otros motivos": "Other reasons",
    "Alemania": "Germany", "Bélgica": "Belgium", "Francia": "France", "Irlanda": "Ireland", "Italia": "Italy",
    "Países Bajos": "Netherlands", "Portugal": "Portugal", "Reino Unido": "United Kingdom",
    "Países nórdicos": "Nordic countries", "Suiza": "Switzerland", "Resto de Europa": "Rest of Europe",
    "Estados Unidos": "United States", "América (sin EE. UU.)": "Americas (excl. USA)", "Resto de América": "Rest of the Americas",
    "Resto del mundo": "Rest of the world",
    "Hoteles y similares": "Hotels and similar", "Vivienda de alquiler": "Rented dwelling", "Camping": "Campsite",
    "Casa rural": "Rural house", "Crucero": "Cruise", "Otro alojamiento de mercado": "Other market accommodation",
    "Vivienda en propiedad": "Owned dwelling", "Vivienda de familiares o amigos": "Family or friends' dwelling",
    "Otro alojamiento no de mercado": "Other non-market accommodation",
    "Carretera": "Road", "Aeropuerto": "Airport", "Puerto": "Port", "Tren": "Train",
    "1 noche": "1 night", "2-3 noches": "2–3 nights", "4-7 noches": "4–7 nights", "8-15 noches": "8–15 nights",
    "Más de 15 noches": "More than 15 nights", "Sin paquete turístico": "No package", "Con paquete turístico": "Package tour",
}

def profile_table(col, order, lang):
    t = prof("País Vasco", col)
    num = es_num if lang == "es" else en_num
    head = "| " + ("Categoría" if lang == "es" else "Category") + " | 2023 | 2024 | 2025 | 2026 |\n|---|---|---|---|---|\n"
    rows = []
    for k in order:
        if k not in t.index:
            continue
        lab = k if lang == "es" else EN_LABELS.get(k, k)
        rows.append(f"| {lab} | " + " | ".join(num(t.loc[k, str(y)]) + (" %" if lang == "es" else "%") for y in [2023, 2024, 2025, 2026]) + " |")
    return head + "\n".join(rows)

def volume_table(lang):
    num = es_num if lang == "es" else en_num
    pc = es_pct if lang == "es" else en_pct
    if lang == "es":
        h = "| Ámbito | 2023 | 2024 | 2025 | 2026 | Var. 2026/2025 |\n|---|---|---|---|---|---|\n"
    else:
        h = "| Area | 2023 | 2024 | 2025 | 2026 | Change 2026/2025 |\n|---|---|---|---|---|---|\n"
    rows = []
    for r in ["País Vasco", "Comunitat Valenciana", "España"]:
        lab = r if lang == "es" or r != "España" else "Spain"
        vals = [num(v(r, y, "turistas_ene_oct") / 1e6, 2) for y in [2023, 2024, 2025, 2026]]
        rows.append(f"| {lab} | " + " | ".join(vals) + f" | {pc(v(r, 2026, 'turistas_ene_oct_var_pct'), sign=True)} |")
    return h + "\n".join(rows)

def business_table(lang):
    num = es_num if lang == "es" else en_num
    pc = es_pct if lang == "es" else en_pct
    if lang == "es":
        h = "| Ámbito | Año | Turistas por negocios | Var. interanual | Cuota sobre el total | Muestra (entrevistas) |\n|---|---|---|---|---|---|\n"
    else:
        h = "| Area | Year | Business tourists | Year-on-year change | Share of total | Sample (interviews) |\n|---|---|---|---|---|---|\n"
    rows = []
    for r in ["País Vasco", "Comunitat Valenciana", "España"]:
        lab = r if lang == "es" or r != "España" else "Spain"
        for y in [2023, 2024, 2025, 2026]:
            n = int(v(r, y, "muestra_negocios_ene_oct"))
            ns = f"{n:,}".replace(",", ".") if lang == "es" else f"{n:,}"
            rows.append(f"| {lab} | {y} | {num(v(r, y, 'negocios_ene_oct'), 0)} | {pc(v(r, y, 'negocios_ene_oct_var_pct'), sign=True)} | {pc(v(r, y, 'cuota_negocios_ene_oct_pct'))} | {ns} |")
    return h + "\n".join(rows)

def spend_table(lang):
    num = es_num if lang == "es" else en_num
    pc = es_pct if lang == "es" else en_pct
    if lang == "es":
        h = "| Ámbito | Año | Gasto total (M€) | Var. | Gasto medio por turista (€) | Gasto medio diario (€) | Estancia media (noches) |\n|---|---|---|---|---|---|---|\n"
    else:
        h = "| Area | Year | Total spend (€ million) | Change | Average spend per tourist (€) | Average daily spend (€) | Average stay (nights) |\n|---|---|---|---|---|---|---|\n"
    rows = []
    for r in ["País Vasco", "Comunitat Valenciana", "España"]:
        lab = r if lang == "es" or r != "España" else "Spain"
        for y in [2023, 2024, 2025, 2026]:
            rows.append(f"| {lab} | {y} | {num(g(r, y, 'gasto_total_meur'))} | {pc(g(r, y, 'gasto_total_meur_var_pct'), sign=True)} | {num(g(r, y, 'gasto_medio_persona_eur'), 0)} | {num(g(r, y, 'gasto_medio_diario_eur'))} | {num(g(r, y, 'estancia_media_noches'))} |")
    return h + "\n".join(rows)

def biz_spend_table(lang):
    num = es_num if lang == "es" else en_num
    if lang == "es":
        h = "| Año | Muestra negocios | Gasto medio por turista, negocios (€) | Estancia media, negocios (noches) | Gasto medio diario, negocios (€) | Gasto medio por turista, ocio (€) |\n|---|---|---|---|---|---|\n"
    else:
        h = "| Year | Business sample | Average spend per business tourist (€) | Average stay, business (nights) | Average daily spend, business (€) | Average spend per leisure tourist (€) |\n|---|---|---|---|---|---|\n"
    rows = []
    for y in [2023, 2024, 2025, 2026]:
        rows.append(f"| {y} | {int(g('País Vasco', y, 'muestra_negocios'))} | {num(g('País Vasco', y, 'gasto_medio_persona_negocios_eur'), 0)} | {num(g('País Vasco', y, 'estancia_media_negocios_noches'))} | {num(g('País Vasco', y, 'gasto_medio_diario_negocios_eur'))} | {num(g('País Vasco', y, 'gasto_medio_persona_ocio_eur'), 0)} |")
    return h + "\n".join(rows)

PV = "País Vasco"
mot = prof(PV, "motivo"); alo = prof(PV, "alojamiento"); res = prof(PV, "pais_residencia"); dur = prof(PV, "duracion"); via = prof(PV, "via_acceso")
C = chr(96)

es = f"""# Turismo internacional en el País Vasco, 2023–2026
## Informe de ejemplo de análisis de encuesta · enero–octubre de cada año

**Autor:** Ayokunle Ademola-John · **Fecha:** diciembre de 2026
**Fuentes:** Instituto Nacional de Estadística (INE), microdatos de FRONTUR (movimientos turísticos en frontera) y EGATUR (encuesta de gasto turístico), enero de 2023 a octubre de 2026. www.ine.es

> **Por qué este ejemplo.** Reproduce el tipo de trabajo que piden los informes sobre turismo y eventos: limpieza y codificación de encuestas, perfil del visitante, viajes de negocios, gasto e impacto económico, y comparación interanual. Los datos son microdatos oficiales de libre acceso; no proceden de ningún cliente.

## 1. Resumen ejecutivo

- **Más turistas internacionales en 2026.** Entre enero y octubre de 2026 el País Vasco recibió **{es_num(v(PV, 2026, 'turistas_ene_oct')/1e6, 2)} millones** de turistas no residentes, un **{es_pct(v(PV, 2026, 'turistas_ene_oct_var_pct'))}** respecto al mismo periodo de 2025. En la Comunitat Valenciana el aumento fue del {es_pct(v('Comunitat Valenciana', 2026, 'turistas_ene_oct_var_pct'), sign=True)} y en el conjunto de España del {es_pct(v('España', 2026, 'turistas_ene_oct_var_pct'), sign=True)}.
- **Menos viajes de negocios.** Los turistas cuyo motivo principal fue "negocios" bajaron un **{es_pct(abs(v(PV, 2026, 'negocios_ene_oct_var_pct')))}** en el País Vasco, hasta unos {es_num(v(PV, 2026, 'negocios_ene_oct'), 0)}, y su peso pasó del {es_pct(v(PV, 2025, 'cuota_negocios_ene_oct_pct'))} al {es_pct(v(PV, 2026, 'cuota_negocios_ene_oct_pct'))}. Aun así, esa cuota casi duplica la media nacional ({es_pct(v('España', 2026, 'cuota_negocios_ene_oct_pct'))}).
- **Más gasto.** El gasto total de los turistas internacionales en el País Vasco creció un **{es_pct(g(PV, 2026, 'gasto_total_meur_var_pct'))}**, hasta **{es_num(g(PV, 2026, 'gasto_total_meur'), 0)} millones de euros**, y el gasto medio por turista subió un {es_pct(g(PV, 2026, 'gasto_medio_persona_eur_var_pct'))}, hasta {es_num(g(PV, 2026, 'gasto_medio_persona_eur'), 0)} €.
- **Estancias algo más largas.** La estancia media pasó de {es_num(g(PV, 2025, 'estancia_media_noches'))} a {es_num(g(PV, 2026, 'estancia_media_noches'))} noches, mientras que el gasto medio diario bajó un {es_pct(abs(g(PV, 2026, 'gasto_medio_diario_eur_var_pct')))}.
- **Francia sigue siendo el principal mercado** ({es_pct(res.loc['Francia', '2026'])} de los turistas en enero–octubre de 2026). El hotel es el alojamiento mayoritario, aunque su peso bajó del {es_pct(alo.loc['Hoteles y similares', '2025'])} al {es_pct(alo.loc['Hoteles y similares', '2026'])}.

## 2. Datos y método

| Elemento | Detalle |
|---|---|
| FRONTUR | 46 ficheros mensuales; {es_num(3024759, 0)} registros de viajeros. Cada registro es un viajero encuestado con un factor de elevación. |
| EGATUR | 46 ficheros mensuales de viajes; {es_num(312558, 0)} registros con gasto, pernoctaciones y factor de elevación. |
| Ámbito | Turistas no residentes (al menos una pernoctación) cuyo destino principal es el País Vasco. Comparación con la Comunitat Valenciana y España. |
| Periodo | Enero–octubre de 2023, 2024, 2025 y 2026, para comparar periodos equivalentes (2026 solo está disponible hasta octubre). |
| Limpieza | Revisión de duplicados (ninguno dentro de cada mes), pesos ausentes o nulos (ninguno) y país de residencia ausente (2 registros, codificados como "Sin dato"). |
| Codificación | Códigos numéricos traducidos a etiquetas según el diseño de registro publicado por el INE. |
| Cálculo | Totales = suma del factor de elevación. Gasto medio por persona = gasto total ponderado / turistas ponderados. Gasto medio diario = gasto total ponderado / pernoctaciones ponderadas. |
| Precisión | Son estimaciones muestrales. En el País Vasco, la muestra de enero–octubre es de unas {es_num(v(PV, 2026, 'muestra_ene_oct'), 0)} entrevistas de FRONTUR y {es_num(g(PV, 2026, 'muestra'), 0)} de EGATUR en 2026; las cifras de negocios se basan en muestras menores y deben leerse con cautela. |

## 3. Volumen de turistas internacionales

{volume_table('es')}

*Millones de turistas no residentes, enero–octubre. Fuente: INE, microdatos FRONTUR. Elaboración propia.*

![Turistas internacionales, enero–octubre](../output/charts/01_turistas_ene_oct.png)

En años completos, el País Vasco recibió {es_num(v(PV, 2023, 'turistas_anual')/1e6, 2)} millones de turistas internacionales en 2023, {es_num(v(PV, 2024, 'turistas_anual')/1e6, 2)} millones en 2024 y {es_num(v(PV, 2025, 'turistas_anual')/1e6, 2)} millones en 2025.

![Serie mensual](../output/charts/02_serie_mensual.png)

La serie mensual muestra una estacionalidad marcada, con máximos en verano. El País Vasco tiene picos menos extremos que la Comunitat Valenciana.

## 4. Perfil del turista (País Vasco, enero–octubre)

### 4.1 Motivo principal del viaje

{profile_table('motivo', ['Ocio y vacaciones', 'Negocios', 'Personal (salud, familia)', 'Estudios', 'Otros motivos'], 'es')}

*Porcentaje de turistas ponderado. Fuente: INE, microdatos FRONTUR. Elaboración propia.*

![Motivo del viaje](../output/charts/03_motivo_pais_vasco.png)

El ocio y las vacaciones ganan peso ({es_pct(mot.loc['Ocio y vacaciones', '2023'])} en 2023; {es_pct(mot.loc['Ocio y vacaciones', '2026'])} en 2026), mientras que los negocios oscilan entre el {es_pct(mot.loc['Negocios', '2026'])} y el {es_pct(mot.loc['Negocios', '2023'])}.

### 4.2 País de residencia

{profile_table('pais_residencia', list(res['2026'].sort_values(ascending=False).index), 'es')}

![País de residencia](../output/charts/04_pais_residencia_pais_vasco.png)

Francia aporta más de un tercio de los turistas, muy por encima de su peso en el conjunto de España. Es coherente con la cercanía de la frontera y con que la carretera sea la principal vía de acceso.

### 4.3 Alojamiento, duración y acceso

{profile_table('alojamiento', list(alo['2026'].sort_values(ascending=False).index), 'es')}

{profile_table('duracion', ['1 noche', '2-3 noches', '4-7 noches', '8-15 noches', 'Más de 15 noches'], 'es')}

{profile_table('via_acceso', ['Carretera', 'Aeropuerto', 'Puerto', 'Tren'], 'es')}

En 2026 baja el peso del hotel y suben la vivienda de alquiler y otros alojamientos no de mercado. Las estancias de una sola noche pasan del {es_pct(dur.loc['1 noche', '2023'])} al {es_pct(dur.loc['1 noche', '2026'])}.

## 5. Viajes de negocios

{business_table('es')}

*Enero–octubre. Fuente: INE, microdatos FRONTUR. Elaboración propia.*

![Negocios](../output/charts/06_negocios_pais_vasco.png)

En el País Vasco los viajes de negocios suben y bajan de un año a otro. En la Comunitat Valenciana, en cambio, crecieron un {es_pct(v('Comunitat Valenciana', 2026, 'negocios_ene_oct_var_pct'))} en 2026.

### Gasto de los turistas de negocios (EGATUR, País Vasco)

{biz_spend_table('es')}

*Fuente: INE, microdatos EGATUR. Elaboración propia.*

En 2026 el gasto medio por turista de negocios sube con fuerza, pero la estancia media ponderada pasa a {es_num(g(PV, 2026, 'estancia_media_negocios_noches'))} noches por la influencia de unos pocos viajes muy largos. Con una muestra de unas {int(g(PV, 2026, 'muestra_negocios'))} entrevistas, esta cifra es poco robusta y no debe usarse sola para sacar conclusiones.

## 6. Gasto turístico e impacto económico directo

{spend_table('es')}

*Enero–octubre. Fuente: INE, microdatos EGATUR. Elaboración propia.*

![Gasto medio](../output/charts/05_gasto_medio.png)

El gasto total es una medida del impacto económico **directo** del turismo internacional en destino. No incluye efectos indirectos ni inducidos, que requerirían un modelo de impacto específico.

## 7. Limitaciones

- Los microdatos públicos no identifican municipios, por lo que el análisis es regional (País Vasco), no de Bilbao ciudad.
- "Negocios" es el motivo principal declarado; incluye, pero no aísla, congresos, ferias y reuniones.
- Los datos de 2026 llegan hasta octubre; por eso todas las comparaciones usan enero–octubre.
- Las estimaciones están sujetas a error de muestreo; el INE no se responsabiliza de los resultados obtenidos por terceros a partir de sus microdatos.

## 8. Reproducibilidad y Power BI

- {C}scripts/download_data.py{C} descarga los microdatos; {C}scripts/analysis.py{C} limpia, codifica, calcula las tablas y genera los gráficos. El mismo proceso está en {C}notebooks/analisis_encuesta.ipynb{C}.
- {C}data/processed/{C} contiene los microdatos limpios y codificados del País Vasco y la Comunitat Valenciana, y {C}output/tables/{C} las tablas agregadas, en CSV listos para cargar en Power BI o Excel.
- {C}powerbi/README.md{C} explica cómo montar un panel de Power BI con estos CSV.

<div class="pagebreak"></div>

# International tourism in the Basque Country 2023–2026
## Sample survey-analysis report · January–October of each year

**Author:** Ayokunle Ademola-John · **Date:** December 2026
**Sources:** Spanish National Statistics Institute (INE), microdata from FRONTUR (border tourism movements) and EGATUR (tourism expenditure survey), January 2023 to October 2026. www.ine.es

> **Why this sample.** It reproduces the kind of work that tourism and events reports ask for: survey cleaning and coding, visitor profile, business trips, spend and economic impact, and year-on-year comparison. The data are official, freely available microdata; they do not come from any client.

## 1. Executive summary

- **More international tourists in 2026.** Between January and October 2026 the Basque Country received **{en_num(v(PV, 2026, 'turistas_ene_oct')/1e6, 2)} million** non-resident tourists, **{en_pct(v(PV, 2026, 'turistas_ene_oct_var_pct'), sign=True)}** on the same period of 2025. The increase was {en_pct(v('Comunitat Valenciana', 2026, 'turistas_ene_oct_var_pct'), sign=True)} in the Valencian Community and {en_pct(v('España', 2026, 'turistas_ene_oct_var_pct'), sign=True)} in Spain as a whole.
- **Fewer business trips.** Tourists whose main purpose was "business" fell by **{en_pct(abs(v(PV, 2026, 'negocios_ene_oct_var_pct')))}** in the Basque Country, to about {en_num(v(PV, 2026, 'negocios_ene_oct'), 0)}, and their share fell from {en_pct(v(PV, 2025, 'cuota_negocios_ene_oct_pct'))} to {en_pct(v(PV, 2026, 'cuota_negocios_ene_oct_pct'))}. Even so, that share is almost twice the national average ({en_pct(v('España', 2026, 'cuota_negocios_ene_oct_pct'))}).
- **Higher spend.** Total spending by international tourists in the Basque Country rose by **{en_pct(g(PV, 2026, 'gasto_total_meur_var_pct'), sign=True)}**, to **€{en_num(g(PV, 2026, 'gasto_total_meur'), 0)} million**, and average spend per tourist rose by {en_pct(g(PV, 2026, 'gasto_medio_persona_eur_var_pct'), sign=True)}, to €{en_num(g(PV, 2026, 'gasto_medio_persona_eur'), 0)}.
- **Slightly longer stays.** The average stay went from {en_num(g(PV, 2025, 'estancia_media_noches'))} to {en_num(g(PV, 2026, 'estancia_media_noches'))} nights, while average daily spend fell by {en_pct(abs(g(PV, 2026, 'gasto_medio_diario_eur_var_pct')))}.
- **France remains the main market** ({en_pct(res.loc['Francia', '2026'])} of tourists in January–October 2026). Hotels are the main accommodation, although their share fell from {en_pct(alo.loc['Hoteles y similares', '2025'])} to {en_pct(alo.loc['Hoteles y similares', '2026'])}.

## 2. Data and method

| Item | Detail |
|---|---|
| FRONTUR | 46 monthly files; {en_num(3024759, 0)} traveller records. Each record is a surveyed traveller with a raising factor. |
| EGATUR | 46 monthly trip files; {en_num(312558, 0)} records with spend, nights and a raising factor. |
| Scope | Non-resident tourists (at least one overnight stay) whose main destination is the Basque Country. Compared with the Valencian Community and Spain. |
| Period | January–October of 2023, 2024, 2025 and 2026, to compare like-for-like periods (2026 is only available up to October). |
| Cleaning | Checked duplicates (none within any month), missing or zero weights (none) and missing country of residence (2 records, coded "Sin dato"). |
| Coding | Numeric codes translated into labels using the record layout published by INE. |
| Calculation | Totals = sum of the raising factor. Average spend per person = weighted total spend / weighted tourists. Average daily spend = weighted total spend / weighted nights. |
| Precision | These are sample estimates. For the Basque Country, the January–October sample is about {en_num(v(PV, 2026, 'muestra_ene_oct'), 0)} FRONTUR interviews and {en_num(g(PV, 2026, 'muestra'), 0)} EGATUR interviews in 2026; business figures rest on smaller samples and should be read with caution. |

## 3. Volume of international tourists

{volume_table('en')}

*Million non-resident tourists, January–October. Source: INE, FRONTUR microdata. Own calculations.*

![International tourists, January–October](../output/charts/01_turistas_ene_oct.png)

For full years, the Basque Country received {en_num(v(PV, 2023, 'turistas_anual')/1e6, 2)} million international tourists in 2023, {en_num(v(PV, 2024, 'turistas_anual')/1e6, 2)} million in 2024 and {en_num(v(PV, 2025, 'turistas_anual')/1e6, 2)} million in 2025.

![Monthly series](../output/charts/02_serie_mensual.png)

The monthly series shows marked seasonality, with peaks in summer. The Basque Country's peaks are less extreme than those of the Valencian Community.

## 4. Tourist profile (Basque Country, January–October)

### 4.1 Main purpose of the trip

{profile_table('motivo', ['Ocio y vacaciones', 'Negocios', 'Personal (salud, familia)', 'Estudios', 'Otros motivos'], 'en')}

*Weighted percentage of tourists. Source: INE, FRONTUR microdata. Own calculations.*

![Trip purpose](../output/charts/03_motivo_pais_vasco.png)

Leisure and holidays gain weight ({en_pct(mot.loc['Ocio y vacaciones', '2023'])} in 2023; {en_pct(mot.loc['Ocio y vacaciones', '2026'])} in 2026), while business fluctuates between {en_pct(mot.loc['Negocios', '2026'])} and {en_pct(mot.loc['Negocios', '2023'])}.

### 4.2 Country of residence

{profile_table('pais_residencia', list(res['2026'].sort_values(ascending=False).index), 'en')}

![Country of residence](../output/charts/04_pais_residencia_pais_vasco.png)

France accounts for more than a third of tourists, far above its share in Spain as a whole. This fits with the nearby border and with road being the main mode of access.

### 4.3 Accommodation, length of stay and access

{profile_table('alojamiento', list(alo['2026'].sort_values(ascending=False).index), 'en')}

{profile_table('duracion', ['1 noche', '2-3 noches', '4-7 noches', '8-15 noches', 'Más de 15 noches'], 'en')}

{profile_table('via_acceso', ['Carretera', 'Aeropuerto', 'Puerto', 'Tren'], 'en')}

In 2026 the hotel share falls while rented dwellings and other non-market accommodation rise. One-night stays fall from {en_pct(dur.loc['1 noche', '2023'])} to {en_pct(dur.loc['1 noche', '2026'])}.

## 5. Business trips

{business_table('en')}

*January–October. Source: INE, FRONTUR microdata. Own calculations.*

![Business](../output/charts/06_negocios_pais_vasco.png)

In the Basque Country business trips rise and fall from year to year. In the Valencian Community, by contrast, they grew by {en_pct(v('Comunitat Valenciana', 2026, 'negocios_ene_oct_var_pct'))} in 2026.

### Spending by business tourists (EGATUR, Basque Country)

{biz_spend_table('en')}

*Source: INE, EGATUR microdata. Own calculations.*

In 2026 average spend per business tourist rises sharply, but the weighted average stay rises to {en_num(g(PV, 2026, 'estancia_media_negocios_noches'))} nights because of a few very long trips. With a sample of about {int(g(PV, 2026, 'muestra_negocios'))} interviews, this figure is not robust and should not be used on its own to draw conclusions.

## 6. Tourism spend and direct economic impact

{spend_table('en')}

*January–October. Source: INE, EGATUR microdata. Own calculations.*

![Average spend](../output/charts/05_gasto_medio.png)

Total spend measures the **direct** economic impact of international tourism at the destination. It does not include indirect or induced effects, which would need a dedicated impact model.

## 7. Limitations

- The public microdata do not identify municipalities, so the analysis is regional (Basque Country), not for the city of Bilbao.
- "Business" is the declared main purpose; it includes, but does not isolate, congresses, trade fairs and meetings.
- 2026 data run to October, so every comparison uses January–October.
- Estimates are subject to sampling error; INE is not responsible for results obtained by third parties from its microdata.

## 8. Reproducibility and Power BI

- {C}scripts/download_data.py{C} downloads the microdata; {C}scripts/analysis.py{C} cleans, codes and calculates the tables and charts. The same process is in {C}notebooks/analisis_encuesta.ipynb{C}.
- {C}data/processed/{C} holds the cleaned, coded microdata for the Basque Country and the Valencian Community, and {C}output/tables/{C} the aggregated tables, as CSVs ready to load into Power BI or Excel.
- {C}powerbi/README.md{C} explains how to build a Power BI dashboard from these CSVs.
"""
os.makedirs(os.path.join(ROOT, "report"), exist_ok=True)
with open(os.path.join(ROOT, "report", "informe-encuesta-turismo.md"), "w") as fh:
    fh.write(es)
print("report written")
