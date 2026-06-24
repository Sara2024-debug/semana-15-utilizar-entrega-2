"""
Semana 15 - Generación de resultados

Versión corregida.
Lee el CSV de producción rural, calcula resultados por finca y genera archivos
para comunicar los resultados del reto colaborativo.
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "produccion_fincas.csv"

RESULTADOS_DIR = BASE_DIR / "resultados"
REPORTE_TXT = RESULTADOS_DIR / "reporte_resultados.txt"
RESUMEN_CSV = RESULTADOS_DIR / "resumen_fincas.csv"


def main():
    print("=== Generación de resultados por finca ===")

    df = pd.read_csv(DATA_FILE)

    total_leche = df["litros_leche"].sum()
    total_maiz = df["kilos_maiz"].sum()
    registros_revision = (df["calidad_dato"] == "revisar").sum()

    resumen = df.groupby("finca").agg({
        "litros_leche": "sum",
        "kilos_maiz": "sum",
        "calidad_dato": "count"
    }).reset_index()

    resumen = resumen.rename(columns={
        "calidad_dato": "cantidad_registros"
    })

    resumen = resumen.sort_values("litros_leche", ascending=False)

    RESULTADOS_DIR.mkdir(parents=True, exist_ok=True)
    resumen.to_csv(RESUMEN_CSV, index=False, encoding="utf-8")

    finca_mayor_leche = resumen.iloc[0]["finca"]
    mayor_leche = resumen.iloc[0]["litros_leche"]

    finca_mayor_maiz = resumen.sort_values("kilos_maiz", ascending=False).iloc[0]["finca"]
    mayor_maiz = resumen.sort_values("kilos_maiz", ascending=False).iloc[0]["kilos_maiz"]

    reporte = []
    reporte.append("REPORTE COLABORATIVO DE PRODUCCION RURAL")
    reporte.append("========================================")
    reporte.append(f"Total de registros analizados: {len(df)}")
    reporte.append(f"Total de leche registrado: {total_leche:.2f} litros")
    reporte.append(f"Total de maiz registrado: {total_maiz:.2f} kilos")
    reporte.append(f"Registros que requieren revision: {registros_revision}")
    reporte.append("")
    reporte.append("Resultados destacados:")
    reporte.append(f"- Finca con mayor produccion de leche: {finca_mayor_leche} ({mayor_leche:.2f} litros)")
    reporte.append(f"- Finca con mayor cosecha de maiz: {finca_mayor_maiz} ({mayor_maiz:.2f} kilos)")
    reporte.append("")
    reporte.append("Resumen por finca:")
    reporte.append(resumen.to_string(index=False))
    reporte.append("")
    reporte.append("Conclusion tecnica:")
    reporte.append("El equipo logro procesar datos rurales, generar un resumen por finca y preparar informacion para comunicar resultados con un recurso visual.")

    REPORTE_TXT.write_text("\n".join(reporte), encoding="utf-8")

    print("Reporte generado en:", REPORTE_TXT)
    print("Resumen CSV generado en:", RESUMEN_CSV)
    print("\nResultado principal:")
    print(f"Mayor produccion de leche: {finca_mayor_leche} ({mayor_leche:.2f} litros)")
    print(f"Mayor cosecha de maiz: {finca_mayor_maiz} ({mayor_maiz:.2f} kilos)")


if __name__ == "__main__":
    main()
