TYPST ?= typst
PYTHON ?= python3
GDPR ?= true
PUBLIC ?= 0
MAX_PAGES ?= 2
CONTACT_FILE ?= contact.env
SITE_DIR ?= _site

ifneq ($(filter 1 true yes,$(PUBLIC)),)
  CV_PHONE :=
  CV_PHONE_URI :=
  CV_EMAIL :=
else
  -include $(CONTACT_FILE)
endif

_strip = $(patsubst "%",%,$(strip $(1)))
PHONE := $(call _strip,$(CV_PHONE))
PHONE_URI := $(call _strip,$(CV_PHONE_URI))
EMAIL := $(call _strip,$(CV_EMAIL))

TYPST_INPUTS := \
	--input gdpr=$(GDPR) \
	--input 'phone=$(PHONE)' \
	--input 'phone_uri=$(PHONE_URI)' \
	--input 'email=$(EMAIL)'

.PHONY: all pdf site check-pages watch clean

all: pdf

pdf:
	$(TYPST) compile --font-path fonts $(TYPST_INPUTS) template.typ Marcin_Jurczak.pdf

check-pages: pdf
	@pages=$$(pdfinfo Marcin_Jurczak.pdf | awk '/^Pages:/ {print $$2}'); \
	echo "Compiled Marcin_Jurczak.pdf: $$pages page(s) (limit: $(MAX_PAGES))"; \
	if [ -z "$$pages" ] || [ "$$pages" -gt "$(MAX_PAGES)" ]; then \
	  echo "ERROR: PDF exceeded $(MAX_PAGES) pages (got $$pages)" >&2; \
	  exit 1; \
	fi

site: pdf
	mkdir -p $(SITE_DIR)
	$(PYTHON) scripts/render_site.py cv.md index.html $(SITE_DIR)/index.html
	cp Marcin_Jurczak.pdf viewer.css viewer.js CNAME $(SITE_DIR)/
	touch $(SITE_DIR)/.nojekyll

watch:
	$(TYPST) watch --font-path fonts $(TYPST_INPUTS) template.typ Marcin_Jurczak.pdf

clean:
	rm -rf Marcin_Jurczak.pdf $(SITE_DIR)
