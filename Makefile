PYTHON = .venv\Scripts\python
SCRIPTS   = Trabajo_PC/validar.py \
          Trabajo_PC/imputar.py \
          Trabajo_PC/transformar.py \
          Trabajo_PC/resumir.py \
          Trabajo_PC/reporte.py

RAW       = data/raw/estudiantes.csv
VALIDADO  = data/interim/validado.csv
REPORTE_V = data/interim/reporte_validacion.txt
IMPUTADO  = data/interim/imputado.csv
TRANSF    = data/processed/transformado.csv
RESUMEN   = data/processed/resumen.txt
REPORTE_F = reports/reporte_final.md

.PHONY: all lint limpiar estado

all: lint $(REPORTE_F)

lint:
	$(PYTHON) -m ruff check $(SCRIPTS)
	$(PYTHON) -m ruff format --check $(SCRIPTS)

$(VALIDADO) $(REPORTE_V): $(RAW) Trabajo_PC/validar.py
	$(PYTHON) Trabajo_PC/validar.py

$(IMPUTADO): $(VALIDADO) Trabajo_PC/imputar.py
	$(PYTHON) Trabajo_PC/imputar.py

$(TRANSF): $(IMPUTADO) Trabajo_PC/transformar.py
	$(PYTHON) Trabajo_PC/transformar.py

$(RESUMEN): $(TRANSF) Trabajo_PC/resumir.py
	$(PYTHON) Trabajo_PC/resumir.py

$(REPORTE_F): $(TRANSF) $(RESUMEN) Trabajo_PC/reporte.py
	$(PYTHON) Trabajo_PC/reporte.py

limpiar:
	rm -f $(VALIDADO) $(REPORTE_V) $(IMPUTADO) $(TRANSF) $(RESUMEN) $(REPORTE_F)

estado:
	@for f in $(VALIDADO) $(REPORTE_V) $(IMPUTADO) $(TRANSF) $(RESUMEN) $(REPORTE_F); do \
		if [ -f $$f ]; then echo "✓ $$f"; else echo "✗ $$f (falta)"; fi; \
	done