TYPST ?= typst
GDPR ?= true

.PHONY: all pdf watch clean

all: pdf

pdf: Marcin_Jurczak.pdf

Marcin_Jurczak.pdf: cv.md template.typ
	$(TYPST) compile --root .. --font-path ../latex/fonts --input gdpr=$(GDPR) template.typ Marcin_Jurczak.pdf

watch:
	$(TYPST) watch --root .. --font-path ../latex/fonts --input gdpr=$(GDPR) template.typ Marcin_Jurczak.pdf

clean:
	rm -f Marcin_Jurczak.pdf
