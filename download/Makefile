all:
	bibm export bibliography.bib
	pdflatex -interaction=batchmode cv
	biber cv
	pdflatex -interaction=batchmode cv
	pdflatex -interaction=batchmode cv
	latexmk -c
	rm cv.bbl
	rm bibliography.bib

clean:
	rm -f cv.pdf
	rm bibliography.bib

