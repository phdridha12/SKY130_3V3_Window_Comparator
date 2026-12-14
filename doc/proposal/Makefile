# Makefile for Chipalooza 4 Window Comparator Proposal
# Document: chipalooza4_proposal_Farah_ridha.tex -> chipalooza4_proposal_Farah_ridha.pdf

DOC = chipalooza4_proposal_Farah_ridha
SRC = $(DOC).tex
PDF = $(DOC).pdf

.PHONY: all pdf clean distclean docker

all: $(PDF)

pdf: $(PDF)

# Try tectonic if available, then latexmk, then pdflatex (2 passes)
$(PDF): $(SRC)
	@if command -v tectonic >/dev/null 2>&1; then \
		echo "Compiling $(SRC) with tectonic..."; \
		tectonic $(SRC); \
	elif command -v latexmk >/dev/null 2>&1; then \
		echo "Compiling $(SRC) with latexmk..."; \
		latexmk -pdf -synctex=1 -interaction=nonstopmode $(SRC); \
	elif command -v pdflatex >/dev/null 2>&1; then \
		echo "Compiling $(SRC) with pdflatex (Pass 1)..."; \
		pdflatex -interaction=nonstopmode $(SRC); \
		echo "Compiling $(SRC) with pdflatex (Pass 2)..."; \
		pdflatex -interaction=nonstopmode $(SRC); \
	else \
		echo "No local LaTeX compiler found. Use 'make docker' or run inside IIC-OSIC-TOOLS container."; \
		exit 1; \
	fi

# Compile using Docker LaTeX container if no local TeX distribution is installed
docker: $(SRC)
	docker run --rm -v "$$(pwd)":/work -w /work ghcr.io/theasp/docker-latex:latest pdflatex $(SRC)
	docker run --rm -v "$$(pwd)":/work -w /work ghcr.io/theasp/docker-latex:latest pdflatex $(SRC)

clean:
	rm -f *.aux *.log *.out *.toc *.synctex.gz *.fdb_latexmk *.fls

distclean: clean
	rm -f $(PDF)
