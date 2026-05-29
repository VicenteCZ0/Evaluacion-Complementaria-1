from pathlib import Path

import pandas as pd

IMPUTADO_PATH: Path = Path("data/interim/imputado.csv")
TRANSFORMADO_PATH: Path = Path("data/processed/transformado.csv")

NOTAS_COLS: list[str] = ["nota1", "nota2", "nota3"]


def categorizar(promedio: float) -> str:
    if promedio >= 6.0:
        return "Destacado"
    elif promedio >= 4.0:
        return "Aprobado"
    return "Reprobado"


def transformar(ruta_entrada: Path, ruta_salida: Path) -> None:
    df = pd.read_csv(ruta_entrada)
    df["promedio"] = df[NOTAS_COLS].mean(axis=1).round(2)
    df["aprobado"] = df["promedio"] >= 4.0
    df["categoria"] = df["promedio"].apply(categorizar)

    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(ruta_salida, index=False)


if __name__ == "__main__":
    transformar(IMPUTADO_PATH, TRANSFORMADO_PATH)
