#!/usr/bin/env python3
"""Limpieza, codificación y análisis de los microdatos FRONTUR y EGATUR (INE).\nCleaning, coding and analysis of the FRONTUR and EGATUR microdata (INE).\n\nUso / usage:\n    python3 scripts/download_data.py      # descarga / download\n    python3 scripts/analysis.py           # tablas y gráficos / tables and charts\n\nSalidas / outputs: data/processed/, output/tables/, output/charts/, output/results.json\n"""
import glob, json, os, re
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.join(os.path.dirname(__file__), "..")
RAW = os.path.join(ROOT, "data", "raw")
PROC = os.path.join(ROOT, "data", "processed")
TAB = os.path.join(ROOT, "output", "tables")
CH = os.path.join(ROOT, "output", "charts")
for d in (PROC, TAB, CH):
    os.makedirs(d, exist_ok=True)

# ---------------------------------------------------------------- etiquetas / labels
CCAA = {"01": "Andalucía", "02": "Aragón", "03": "Asturias", "04": "Illes Balears", "05": "Canarias",
        "06": "Cantabria", "07": "Castilla y León", "08": "Castilla-La Mancha", "09": "Cataluña",
        "10": "Comunitat Valenciana", "11": "Extremadura", "12": "Galicia", "13": "Comunidad de Madrid",
        "14": "Región de Murcia", "15": "Navarra", "16": "País Vasco", "17": "La Rioja", "18": "Ceuta",
        "19": "Melilla", "98": "Tránsito"}
F_RES = {"1": "Alemania", "2": "Bélgica", "3": "España", "4": "Francia", "5": "Irlanda", "6": "Italia",
         "7": "Países Bajos", "8": "Portugal", "9": "Reino Unido", "10": "Países nórdicos", "11": "Rusia",
         "12": "Suiza", "13": "Resto de Europa", "14": "Estados Unidos", "15": "América (sin EE. UU.)",
         "16": "Resto del mundo"}
E_PAIS = {"01": "Alemania", "02": "Bélgica", "03": "Francia", "04": "Irlanda", "05": "Italia",
          "06": "Países Bajos", "07": "Portugal", "08": "Reino Unido", "09": "Suiza", "10": "Rusia",
          "11": "Países nórdicos", "12": "Resto de Europa", "13": "Estados Unidos", "14": "Resto de América",
          "15": "Resto del mundo"}
VIA = {"1": "Carretera", "2": "Aeropuerto", "3": "Puerto", "4": "Tren"}
F_ALOJA = {"1": "Hoteles y similares", "2": "Vivienda de alquiler", "3": "Camping", "4": "Casa rural",
           "5": "Crucero", "6": "Otro alojamiento de mercado", "7": "Vivienda en propiedad",
           "8": "Vivienda de familiares o amigos", "9": "Otro alojamiento no de mercado", "0": "No procede"}
E_ALOJA = {"1": "Hoteles y similares", "2": "Resto de mercado", "3": "Alojamiento no de mercado"}
MOTIVO = {"1": "Ocio y vacaciones", "2": "Negocios", "3": "Estudios", "4": "Personal (salud, familia)",
          "5": "Otros motivos", "0": "No procede"}
E_MOTIVO = {"1": "Ocio y vacaciones", "2": "Negocios", "3": "Resto"}
DUR = {"1": "Sin pernoctación", "2": "1 noche", "3": "2-3 noches", "4": "4-7 noches", "5": "8-15 noches",
       "6": "Más de 15 noches"}
PAQ = {"1": "Con paquete turístico", "6": "Sin paquete turístico", "0": "No procede"}
TIPO = {"2": "Turista", "3": "Excursionista", "8": "Turista en tránsito"}

PV, CV = "16", "10"
YEARS = [2023, 2024, 2025, 2026]

# ---------------------------------------------------------------- carga / loading
def load_frontur():
    frames, log = [], []
    for f in sorted(glob.glob(os.path.join(RAW, "frontur", "*", "*.txt"))):
        m, y = re.search(r"frontur/(\d+)_(\d+)/", f).groups()
        d = pd.read_csv(f, sep=";", dtype=str)
        d["year"], d["month"] = 2000 + int(y), int(m)
        log.append({"file": os.path.relpath(f, ROOT), "rows": len(d)})
        frames.append(d)
    d = pd.concat(frames, ignore_index=True)
    return d, pd.DataFrame(log)

def load_egatur():
    frames = []
    for f in sorted(glob.glob(os.path.join(RAW, "egatur", "*", "elevado_*.txt"))):
        d = pd.read_csv(f, sep=";", dtype=str)
        d["year"] = d["mm_aaaa"].str[2:].astype(int)
        d["month"] = d["mm_aaaa"].str[:2].astype(int)
        frames.append(d)
    return pd.concat(frames, ignore_index=True)

def clean_frontur(d):
    checks = {}
    checks["rows_raw"] = len(d)
    checks["duplicate_ids_within_month"] = int(d.duplicated(["A0_1", "year", "month"]).sum())
    d["Factor"] = pd.to_numeric(d["Factor"], errors="coerce")
    checks["missing_weight"] = int(d["Factor"].isna().sum())
    checks["missing_residence"] = int(d["Residencia"].isna().sum())
    d = d[d["Factor"].notna() & (d["Factor"] > 0)].copy()
    d["Residencia"] = d["Residencia"].fillna("NA")
    # codificación / coding
    d["tipo_viajero"] = d["A0_7"].map(TIPO)
    d["via_acceso"] = d["A1"].map(VIA)
    d["pais_residencia"] = d["Residencia"].map(F_RES).fillna("Sin dato")
    d["destino"] = d["CCAA"].map(CCAA)
    d["alojamiento"] = d["A14"].map(F_ALOJA)
    d["motivo"] = d["A15"].map(MOTIVO)
    d["paquete"] = d["A16"].map(PAQ)
    d["duracion"] = d["A13_1"].map(DUR)
    d["periodo"] = np.where(d["month"] <= 10, "ene-oct", "nov-dic")
    checks["rows_clean"] = len(d)
    checks["unmapped_codes"] = {c: int(d[c].isna().sum()) for c in
                                ["tipo_viajero", "via_acceso", "destino", "alojamiento", "motivo", "paquete", "duracion"]}
    return d, checks

def clean_egatur(e):
    checks = {"rows_raw": len(e)}
    for c in ["A13", "gastototal", "factoregatur"]:
        e[c] = pd.to_numeric(e[c], errors="coerce")
    checks["duplicate_ids_within_month"] = int(e.duplicated(["A0_1", "year", "month"]).sum())
    bad = e["factoregatur"].isna() | (e["factoregatur"] <= 0) | e["gastototal"].isna()
    checks["dropped_missing_or_zero_weight_or_spend"] = int(bad.sum())
    e = e[~bad].copy()
    e["tipo_viajero"] = e["A0_7"].map(TIPO)
    e["pais_residencia"] = e["pais"].map(E_PAIS)
    e["destino"] = e["ccaa"].map(CCAA)
    e["alojamiento"] = e["aloja"].map(E_ALOJA)
    e["motivo"] = e["motivo"].map(E_MOTIVO)
    e["paquete"] = e["A16"].map(PAQ)
    e["via_salida"] = e["A1"].map(VIA)
    e["pernoctaciones"] = e["A13"]
    checks["rows_clean"] = len(e)
    return e, checks

# ---------------------------------------------------------------- utilidades / helpers
def wsum(df, w):
    return float(df[w].sum())

def share(df, col, w):
    t = df.groupby(col)[w].sum()
    return (t / t.sum() * 100).sort_values(ascending=False)

def pct(a, b):
    return (a / b - 1) * 100 if b else np.nan

def period_slice(df, year, ytd=True):
    s = df[df["year"] == year]
    return s[s["month"] <= 10] if ytd else s

# ---------------------------------------------------------------- análisis / analysis
def main():
    f_raw, files = load_frontur()
    f, f_checks = clean_frontur(f_raw)
    e_raw = load_egatur()
    e, e_checks = clean_egatur(e_raw)

    tourists = f[f["A0_7"] == "2"].copy()          # turistas no residentes / non-resident tourists
    eg_t = e[e["A0_7"] == "2"].copy()               # turistas en EGATUR / tourists in EGATUR

    keep_f = ["year", "month", "tipo_viajero", "via_acceso", "pais_residencia", "destino",
              "alojamiento", "motivo", "paquete", "duracion", "Factor"]
    tourists[tourists["CCAA"].isin([PV, CV])][keep_f].to_csv(
        os.path.join(PROC, "frontur_turistas_pais_vasco_c_valenciana_2023_2026.csv.gz"), index=False,
        compression="gzip", float_format="%.4f")
    keep_e = ["year", "month", "tipo_viajero", "via_salida", "pais_residencia", "destino", "alojamiento",
              "motivo", "paquete", "pernoctaciones", "gastototal", "factoregatur"]
    eg_t[eg_t["ccaa"].isin([PV, CV])][keep_e].to_csv(
        os.path.join(PROC, "egatur_turistas_pais_vasco_c_valenciana_2023_2026.csv.gz"), index=False,
        compression="gzip", float_format="%.4f")

    R = {"checks": {"frontur": f_checks, "egatur": e_checks, "frontur_files": len(files)}}

    regions = {"País Vasco": PV, "Comunitat Valenciana": CV, "España": None}
    # --- volumen / volume: años completos y enero-octubre
    vol = []
    for name, code in regions.items():
        s = tourists if code is None else tourists[tourists["CCAA"] == code]
        for y in YEARS:
            full = s[s["year"] == y]
            ytd = full[full["month"] <= 10]
            vol.append({"region": name, "year": y,
                        "turistas_ene_oct": wsum(ytd, "Factor"), "muestra_ene_oct": len(ytd),
                        "turistas_anual": wsum(full, "Factor") if y < 2026 else np.nan,
                        "muestra_anual": len(full) if y < 2026 else np.nan,
                        "negocios_ene_oct": wsum(ytd[ytd["A15"] == "2"], "Factor"),
                        "muestra_negocios_ene_oct": int((ytd["A15"] == "2").sum()),
                        "negocios_anual": wsum(full[full["A15"] == "2"], "Factor") if y < 2026 else np.nan})
    vol = pd.DataFrame(vol)
    for col in ["turistas_ene_oct", "negocios_ene_oct"]:
        vol[col + "_var_pct"] = vol.groupby("region")[col].pct_change() * 100
    vol["cuota_negocios_ene_oct_pct"] = vol["negocios_ene_oct"] / vol["turistas_ene_oct"] * 100
    vol.to_csv(os.path.join(TAB, "volumen_turistas_negocios.csv"), index=False)
    R["volumen"] = vol.round(2).to_dict(orient="records")

    # --- serie mensual / monthly series
    ms = tourists[tourists["CCAA"].isin([PV, CV])].groupby(["destino", "year", "month"])["Factor"].sum().reset_index()
    ms.to_csv(os.path.join(TAB, "serie_mensual_turistas.csv"), index=False)

    # --- perfil enero-octubre / profile January-October
    profiles = {}
    for name, code in regions.items():
        s = tourists if code is None else tourists[tourists["CCAA"] == code]
        prof = {}
        for col in ["pais_residencia", "motivo", "alojamiento", "duracion", "via_acceso", "paquete"]:
            tab = pd.DataFrame({str(y): share(period_slice(s, y), col, "Factor") for y in YEARS}).fillna(0)
            tab.index.name = col
            tab.round(2).to_csv(os.path.join(TAB, f"perfil_{name.replace(' ', '_').replace('í', 'i')}_{col}.csv"))
            prof[col] = tab.round(2).to_dict()
        profiles[name] = prof
    R["perfil"] = profiles

    # --- gasto EGATUR / EGATUR spend
    spend = []
    for name, code in regions.items():
        s = eg_t if code is None else eg_t[eg_t["ccaa"] == code]
        for y in YEARS:
            ytd = period_slice(s, y)
            W = ytd["factoregatur"]
            total = float((ytd["gastototal"] * W).sum())
            tourists_w = float(W.sum())
            nights = float((ytd["pernoctaciones"] * W).sum())
            row = {"region": name, "year": y, "muestra": len(ytd),
                   "gasto_total_meur": total / 1e6,
                   "gasto_medio_persona_eur": total / tourists_w,
                   "gasto_medio_diario_eur": total / nights,
                   "estancia_media_noches": nights / tourists_w}
            for mot, lab in [("Negocios", "negocios"), ("Ocio y vacaciones", "ocio")]:
                sm = ytd[ytd["motivo"] == mot]
                wm = sm["factoregatur"]
                row[f"muestra_{lab}"] = len(sm)
                row[f"gasto_medio_persona_{lab}_eur"] = float((sm["gastototal"] * wm).sum() / wm.sum()) if len(sm) else np.nan
                row[f"estancia_media_{lab}_noches"] = float((sm["pernoctaciones"] * wm).sum() / wm.sum()) if len(sm) else np.nan
                row[f"gasto_medio_diario_{lab}_eur"] = float((sm["gastototal"] * wm).sum() / (sm["pernoctaciones"] * wm).sum()) if len(sm) else np.nan
            spend.append(row)
    spend = pd.DataFrame(spend)
    for col in ["gasto_total_meur", "gasto_medio_persona_eur", "gasto_medio_diario_eur", "estancia_media_noches"]:
        spend[col + "_var_pct"] = spend.groupby("region")[col].pct_change() * 100
    spend.to_csv(os.path.join(TAB, "gasto_egatur_ene_oct.csv"), index=False)
    R["gasto"] = spend.round(2).to_dict(orient="records")

    # gasto por país de residencia, País Vasco, ene-oct 2025 y 2026
    s = eg_t[eg_t["ccaa"] == PV]
    rows = []
    for y in [2025, 2026]:
        ytd = period_slice(s, y)
        g = ytd.groupby("pais_residencia").apply(lambda x: pd.Series({
            "muestra": len(x), "turistas": x["factoregatur"].sum(),
            "gasto_medio_persona": (x["gastototal"] * x["factoregatur"]).sum() / x["factoregatur"].sum()}))
        g["year"] = y
        rows.append(g.reset_index())
    pd.concat(rows).round(2).to_csv(os.path.join(TAB, "gasto_pais_residencia_pais_vasco.csv"), index=False)

    make_charts(vol, ms, tourists, spend)
    with open(os.path.join(ROOT, "output", "results.json"), "w") as fh:
        json.dump(R, fh, ensure_ascii=False, indent=1, default=float)
    print(json.dumps(R["checks"], indent=1))
    print(vol.round(1).to_string())
    print(spend.round(1).to_string())

# ---------------------------------------------------------------- gráficos / charts
TEAL, NAVY, AMBER, GREY = "#0F766E", "#1B3A5B", "#C2410C", "#94A3B8"
plt.rcParams.update({"font.family": "Carlito", "font.size": 11, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titleweight": "bold"})
LABEL = "Proyecto demo de Ayokunle Ademola-John – no es un contrato con un cliente · Demo project – not a client contract"

def finish(fig, name, source):
    fig.text(0.01, 0.005, LABEL + "\n" + source, fontsize=7, color="#5B6472", ha="left")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(os.path.join(CH, name), dpi=160)
    plt.close(fig)

SRC_F = "Fuente: INE, microdatos FRONTUR, enero 2023 – octubre 2026. Elaboración propia."
SRC_E = "Fuente: INE, microdatos EGATUR, enero 2023 – octubre 2026. Elaboración propia."

def make_charts(vol, ms, tourists, spend):
    # 1. turistas enero-octubre por año
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
    for ax, reg in zip(axes, ["País Vasco", "Comunitat Valenciana"]):
        v = vol[vol.region == reg]
        bars = ax.bar(v.year.astype(str), v.turistas_ene_oct / 1e6, color=[GREY, GREY, NAVY, TEAL])
        for b, val, var in zip(bars, v.turistas_ene_oct / 1e6, v.turistas_ene_oct_var_pct):
            txt = f"{val:.2f}".replace(".", ",")
            if not np.isnan(var):
                txt += f"\n({var:+.1f} %)".replace(".", ",")
            ax.text(b.get_x() + b.get_width() / 2, b.get_height(), txt, ha="center", va="bottom", fontsize=9)
        ax.set_title(f"{reg}: turistas internacionales, enero–octubre\n{reg}: international tourists, January–October", fontsize=10)
        ax.set_ylabel("Millones / million")
        ax.set_ylim(0, (v.turistas_ene_oct / 1e6).max() * 1.25)
    finish(fig, "01_turistas_ene_oct.png", SRC_F)

    # 2. serie mensual
    fig, axes = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
    for ax, reg in zip(axes, ["País Vasco", "Comunitat Valenciana"]):
        s = ms[ms.destino == reg].copy()
        s["t"] = pd.to_datetime(dict(year=s.year, month=s.month, day=1))
        ax.plot(s.t, s.Factor / 1e3, color=TEAL, lw=2)
        ax.set_title(f"{reg}: turistas internacionales por mes / international tourists per month", fontsize=10)
        ax.set_ylabel("Miles / thousand")
    finish(fig, "02_serie_mensual.png", SRC_F)

    # 3. motivo del viaje, País Vasco, ene-oct
    s = tourists[tourists.CCAA == PV]
    order = ["Ocio y vacaciones", "Negocios", "Personal (salud, familia)", "Estudios", "Otros motivos"]
    tab = pd.DataFrame({y: share(period_slice(s, y), "motivo", "Factor") for y in YEARS}).fillna(0).reindex(order)
    fig, ax = plt.subplots(figsize=(10, 4.4))
    x = np.arange(len(order)); w = 0.2
    cols = [GREY, "#CBD5E1", NAVY, TEAL]
    for i, y in enumerate(YEARS):
        ax.bar(x + (i - 1.5) * w, tab[y], w, label=f"{y}", color=cols[i])
    ax.set_xticks(x); ax.set_xticklabels(order)
    ax.set_ylabel("% de turistas / % of tourists")
    ax.set_title("País Vasco: motivo principal del viaje, enero–octubre / main trip purpose, January–October", fontsize=11)
    ax.legend(ncol=4, frameon=False)
    finish(fig, "03_motivo_pais_vasco.png", SRC_F)

    # 4. país de residencia, País Vasco ene-oct 2025 vs 2026
    tab = pd.DataFrame({y: share(period_slice(s, y), "pais_residencia", "Factor") for y in [2025, 2026]}).fillna(0)
    tab = tab.sort_values(2026, ascending=True).tail(10)
    fig, ax = plt.subplots(figsize=(10, 4.8))
    y = np.arange(len(tab))
    ax.barh(y - 0.2, tab[2025], 0.4, label="2025", color=NAVY)
    ax.barh(y + 0.2, tab[2026], 0.4, label="2026", color=TEAL)
    ax.set_yticks(y); ax.set_yticklabels(tab.index)
    ax.set_xlabel("% de turistas / % of tourists")
    ax.set_title("País Vasco: país de residencia, enero–octubre / country of residence, January–October", fontsize=11)
    ax.legend(frameon=False)
    finish(fig, "04_pais_residencia_pais_vasco.png", SRC_F)

    # 5. gasto medio por persona y diario
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
    for ax, col, t in zip(axes, ["gasto_medio_persona_eur", "gasto_medio_diario_eur"],
                          ["Gasto medio por turista (€) / average spend per tourist", "Gasto medio diario (€) / average daily spend"]):
        for reg, c in [("País Vasco", TEAL), ("Comunitat Valenciana", AMBER), ("España", NAVY)]:
            v = spend[spend.region == reg]
            ax.plot(v.year.astype(str), v[col], marker="o", lw=2, color=c, label=reg)
        ax.set_title(t + ", enero–octubre", fontsize=10)
        ax.legend(frameon=False, fontsize=9)
    finish(fig, "05_gasto_medio.png", SRC_E)

    # 6. negocios: volumen y gasto
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
    v = vol[vol.region == "País Vasco"]
    axes[0].bar(v.year.astype(str), v.negocios_ene_oct / 1e3, color=[GREY, GREY, NAVY, TEAL])
    for i, (yr, val) in enumerate(zip(v.year, v.negocios_ene_oct / 1e3)):
        axes[0].text(i, val, f"{val:.0f}", ha="center", va="bottom", fontsize=9)
    axes[0].set_title("País Vasco: turistas por negocios, enero–octubre (miles)\nbusiness tourists, January–October (thousand)", fontsize=10)
    axes[0].set_ylim(0, (v.negocios_ene_oct / 1e3).max() * 1.2)
    sp = spend[spend.region == "País Vasco"]
    x = np.arange(len(YEARS))
    axes[1].bar(x - 0.2, sp.gasto_medio_persona_negocios_eur, 0.4, label="Negocios / business", color=AMBER)
    axes[1].bar(x + 0.2, sp.gasto_medio_persona_ocio_eur, 0.4, label="Ocio / leisure", color=TEAL)
    axes[1].set_xticks(x); axes[1].set_xticklabels([str(y) for y in YEARS])
    axes[1].set_title("País Vasco: gasto medio por turista según motivo, enero–octubre\naverage spend per tourist by purpose", fontsize=10)
    axes[1].legend(frameon=False, fontsize=9)
    finish(fig, "06_negocios_pais_vasco.png", SRC_F + " " + SRC_E)

if __name__ == "__main__":
    main()
