"""
Semana 15 - Generación de recurso visual

Versión corregida.
Crea un gráfico de barras para comunicar la producción total de leche por finca.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTADOS_DIR = BASE_DIR / "resultados"

RESUMEN_CSV = RESULTADOS_DIR / "resumen_fincas.csv"
GRAFICO = RESULTADOS_DIR / "grafico_produccion_leche.png"


def main():
    print("=== Generación de gráfico ===")

    resumen = pd.read_csv(RESUMEN_CSV)
    resumen = resumen.sort_values("litros_leche", ascending=False)

    plt.figure(figsize=(10, 6))
    plt.bar(resumen["finca"], resumen["litros_leche"])
    plt.title("Producción total de leche por finca")
    plt.xlabel("Finca")
    plt.ylabel("Litros de leche")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    RESULTADOS_DIR.mkdir(parents=True, exist_ok=True)
    plt.savefig(GRAFICO)
    plt.close()

    print("Gráfico generado en:", GRAFICO)


if __name__ == "__main__":
    main()
