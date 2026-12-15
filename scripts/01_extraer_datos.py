"""Arma el extracto de Puno a partir de la ENA limpia.

Fuente: Encuesta Nacional Agropecuaria (ENA) del INEI, rondas 2016, 2017, 2019 y 2022-2025.
El archivo 08_limpio.parquet (196,566 productores de todo el Perú, ya limpios) está publicado en
https://github.com/ROBERTHGONZALES/credito-agro-ena-r (carpeta data/etapas).

Uso:
    python scripts/01_extraer_datos.py RUTA/08_limpio.parquet
"""
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
origen = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ.parent / "data" / "etapas" / "08_limpio.parquet"

# Variables que se usan y su nombre corto en el extracto
VARIABLES = {
    "ANIO": "anio",
    "ACCESO_CREDITO": "credito",
    "EDAD": "edad",
    "SEXO_MUJER": "mujer",
    "EDUCACION": "educacion",
    "LENGUA_NATIVA": "lengua_nativa",
    "TAM_HOGAR": "tam_hogar",
    "SUP_COSECHADA_HA": "sup_cosechada_ha",
    "N_CULTIVOS": "n_cultivos",
    "PCT_CULTIVOS_RIEGO": "pct_riego",
    "USA_ABONOS": "usa_abonos",
    "USA_FERTILIZANTES": "usa_fertilizantes",
    "VENDE_CULTIVOS": "vende_cultivos",
    "N_ESPECIES_PECUARIAS": "n_especies_pecuarias",
    "ASOCIADO": "asociado",
    "CAPACITACION": "capacitacion",
    "ASISTENCIA_TECNICA": "asistencia_tecnica",
    "REGION": "zona",
}

ena = pd.read_parquet(origen, columns=list(VARIABLES) + ["DEPARTAMENTO"])
puno = ena[ena["DEPARTAMENTO"] == "21"].drop(columns="DEPARTAMENTO").rename(columns=VARIABLES)
puno["zona"] = puno["zona"].map({1: "costa", 2: "sierra", 3: "selva"})
for c in puno.columns:
    if c not in ("zona", "sup_cosechada_ha", "pct_riego"):
        puno[c] = puno[c].astype(int)

salida = RAIZ / "datos" / "credito_puno.csv"
puno.to_csv(salida, index=False)
print(f"{len(puno):,} productores de Puno guardados en {salida.relative_to(RAIZ)}")
print(f"Con crédito: {puno['credito'].sum():,} ({puno['credito'].mean():.1%})")
