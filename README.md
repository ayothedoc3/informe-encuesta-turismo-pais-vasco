# Informe de ejemplo: turismo internacional en el País Vasco 2023–2026 · Sample report: international tourism in the Basque Country

> **Proyecto demo de Ayokunle Ademola-John – no es un contrato con un cliente**
> **Demo project by Ayokunle Ademola-John – not a client contract**

## Español

Ejemplo de análisis de encuesta con microdatos oficiales: limpieza, codificación, perfil del visitante, viajes de negocios, gasto y comparación interanual (enero–octubre de cada año). El informe está en español y después en inglés.

- **Informe (PDF):** [report/informe-encuesta-turismo.pdf](report/informe-encuesta-turismo.pdf)
- **Cuaderno:** [notebooks/analisis_encuesta.ipynb](notebooks/analisis_encuesta.ipynb)
- **Scripts:** [scripts/download_data.py](scripts/download_data.py), [scripts/analysis.py](scripts/analysis.py), [scripts/build_report.py](scripts/build_report.py)
- **Tablas:** [output/tables](output/tables) · **Gráficos:** [output/charts](output/charts) · **Microdatos limpios:** [data/processed](data/processed)
- **Power BI:** [powerbi/README.md](powerbi/README.md)

### Datos
INE, microdatos de FRONTUR y EGATUR, enero 2023 – octubre 2026: https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736176996&menu=resultados&idp=1254735576863

Los microdatos originales no se incluyen por su tamaño; el script de descarga los obtiene del INE. Al reutilizarlos hay que citar al INE como fuente.

### Reproducir
```
pip install pandas matplotlib jupyter
python3 scripts/download_data.py
python3 scripts/analysis.py
python3 scripts/build_report.py
```

## English

A sample survey analysis using official microdata: cleaning, coding, visitor profile, business trips, spend and year-on-year comparison (January–October of each year). The report is in Spanish followed by English.

Raw microdata are not included because of their size; the download script fetches them from INE. INE must be cited as the source when reusing them. This is demonstration work, not a client deliverable.
