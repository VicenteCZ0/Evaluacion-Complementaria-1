from pathlib import Path

import pandas as pd

VALIDADO_PATH: Path = Path("data/interim/validado.csv")
IMPUTADO_PATH: Path = Path("data/interim/imputado.csv")

NOTAS_COLS: list[str] = ["nota1", "nota2", "nota3"]
ASISTENCIA_COL: str = "asistencia"


def imputar(ruta_entrada: Path, ruta_salida: Path) -> None:
    df = pd.read_csv(ruta_entrada)

    for col in NOTAS_COLS:
        mediana = df[col].median()
        df[col] = df[col].fillna(mediana)

    media_asistencia = round(df[ASISTENCIA_COL].mean())
    df[ASISTENCIA_COL] = df[ASISTENCIA_COL].fillna(media_asistencia)

    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(ruta_salida, index=False)


if __name__ == "__main__":
    imputar(VALIDADO_PATH, IMPUTADO_PATH)
