from pathlib import Path

import pandas as pd

RAW_PATH: Path = Path("data/raw/estudiantes.csv")
VALIDADO_PATH: Path = Path("data/interim/validado.csv")
REPORTE_PATH: Path = Path("data/interim/reporte_validacion.txt")


def validar(ruta_entrada: Path, ruta_salida: Path, ruta_reporte: Path) -> None:
    df = pd.read_csv(ruta_entrada)
    df["tiene_faltantes"] = df.isnull().any(axis=1)

    faltantes_por_col = df.isnull().sum()
    filas_con_faltantes = df[df["tiene_faltantes"]]["nombre"].tolist()

    notas_cols = ["nota1", "nota2", "nota3"]
    fuera_rango: list[str] = []
    for col in notas_cols:
        invalidos = df[df[col].notna() & ((df[col] < 1.0) | (df[col] > 7.0))]["nombre"].tolist()
        if invalidos:
            fuera_rango.append(f"{col}: {invalidos}")

    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(ruta_salida, index=False)

    with open(ruta_reporte, "w", encoding="utf-8") as f:
        f.write("Reporte de Validación\n\n")
        f.write("Faltantes por columna:\n")
        for col, n in faltantes_por_col.items():
            f.write(f"  {col}: {n}\n")
        f.write(f"\nFilas con faltantes: {filas_con_faltantes}\n")
        if fuera_rango:
            f.write(f"\nValores fuera de rango [1.0-7.0]:\n  {fuera_rango}\n")
        else:
            f.write("\nNo hay valores fuera del rango esperado.\n")


if __name__ == "__main__":
    validar(RAW_PATH, VALIDADO_PATH, REPORTE_PATH)
