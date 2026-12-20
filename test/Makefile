# Makefile para generar la ficha PDF rellenada
# Uso: make pdf

PDF_ORIGEN = ficha.pdf
PDF_SALIDA = out/ficha_rellenada.pdf
SCRIPT = rellenar.py

.PHONY: pdf clean

pdf: $(PDF_SALIDA)

$(PDF_SALIDA): $(PDF_ORIGEN) $(SCRIPT)
	mkdir -p out
	python3 $(SCRIPT) $(PDF_ORIGEN) $(PDF_SALIDA)

clean:
	rm -rf out/
