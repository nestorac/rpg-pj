# Makefile para generar fichas PDF rellenadas a partir de los Markdown en fichas/
# Uso: make pdf

PDF_ORIGEN = ficha.pdf
SCRIPT = rellenar.py
FICHAS_DIR = fichas
OUT_DIR = out

FICHAS_MD = $(wildcard $(FICHAS_DIR)/*.md)
PDFS = $(patsubst $(FICHAS_DIR)/%.md,$(OUT_DIR)/%.pdf,$(FICHAS_MD))

.PHONY: pdf clean

pdf: $(PDFS)

$(OUT_DIR)/%.pdf: $(FICHAS_DIR)/%.md $(SCRIPT) $(PDF_ORIGEN)
	@mkdir -p $(OUT_DIR)
	python3 $(SCRIPT) $< $@

clean:
	rm -rf $(OUT_DIR)/
