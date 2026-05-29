from pathlib import Path

import pandas as pd

TRANSFORMADO_PATH: Path = Path("data/processed/transformado.csv")
RESUMEN_PATH: Path = Path("data/processed/resumen.txt")


def resumir(ruta_entrada: Path, ruta_salida: Path) -> None:
    df = pd.read_csv(ruta_entrada)

    total = len(df)
    promedio_general = round(df["promedio"].mean(), 2)
    nota_min = df[["nota1", "nota2", "nota3"]].min().min()
    nota_max = df[["nota1", "nota2", "nota3"]].max().max()
    pct_aprobados = round(df["aprobado"].mean() * 100, 1)
    conteo = df["categoria"].value_counts().to_dict()
    prom_asistencia = round(df["asistencia"].mean(), 1)

    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta_salida, "w", encoding="utf-8") as f:
        f.write(f"Total de estudiantes: {total}\n")
        f.write(f"Promedio general: {promedio_general}\n")
        f.write(f"Nota mínima: {nota_min}\n")
        f.write(f"Nota máxima: {nota_max}\n")
        f.write(f"Aprobados: {pct_aprobados}%\n")
        for cat, cnt in conteo.items():
            f.write(f"{cat}: {cnt}\n")
        f.write(f"Promedio asistencia: {prom_asistencia}%\n")


if __name__ == "__main__":
    resumir(TRANSFORMADO_PATH, RESUMEN_PATH)
