from datetime import date
from pathlib import Path

import pandas as pd

TRANSFORMADO_PATH: Path = Path("data/processed/transformado.csv")
RESUMEN_PATH: Path = Path("data/processed/resumen.txt")
REPORTE_PATH: Path = Path("reports/reporte_final.md")


def reporte(
    ruta_transformado: Path,
    ruta_resumen: Path,
    ruta_salida: Path,
) -> None:
    df = pd.read_csv(ruta_transformado)
    resumen = ruta_resumen.read_text(encoding="utf-8")

    imputados = df[df["tiene_faltantes"]]["nombre"].tolist()

    tabla = df[
        ["nombre", "nota1", "nota2", "nota3", "promedio", "aprobado", "categoria"]
    ].to_markdown(index=False)

    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta_salida, "w", encoding="utf-8") as f:
        f.write("# Reporte Final del Curso\n\n")
        f.write(f"**Fecha de generación:** {date.today()}\n\n")
        f.write("## Resultados por estudiante\n\n")
        f.write(tabla + "\n\n")
        f.write("## Resumen estadístico\n\n")
        f.write("```\n" + resumen + "```\n\n")
        f.write("## Observaciones sobre imputación\n\n")
        f.write(f"Se imputaron datos en {len(imputados)} estudiante(s): {', '.join(imputados)}.\n")


if __name__ == "__main__":
    reporte(TRANSFORMADO_PATH, RESUMEN_PATH, REPORTE_PATH)
