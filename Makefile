TYPST ?= typst
PYTHON ?= python3
GDPR ?= true
PUBLIC ?= 0
CONTACT_FILE ?= contact.env
SITE_DIR ?= _site
SITE_FONTS := Roboto-Regular.ttf Roboto-Italic.ttf Roboto-Medium.ttf Roboto-Bold.ttf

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

.PHONY: all pdf html site watch clean

all: pdf

pdf:
	$(TYPST) compile --font-path fonts $(TYPST_INPUTS) template.typ Marcin_Jurczak.pdf

html:
	mkdir -p $(SITE_DIR)/fonts
	$(PYTHON) scripts/build_html.py \
		--input cv.md \
		--output $(SITE_DIR)/index.html \
		--pdf Marcin_Jurczak.pdf \
		--gdpr '$(GDPR)' \
		--phone '$(PHONE)' \
		--phone-uri '$(PHONE_URI)' \
		--email '$(EMAIL)'
	cp $(addprefix fonts/,$(SITE_FONTS)) $(SITE_DIR)/fonts/
	touch $(SITE_DIR)/.nojekyll

site: pdf html
	cp Marcin_Jurczak.pdf $(SITE_DIR)/Marcin_Jurczak.pdf

watch:
	$(TYPST) watch --font-path fonts $(TYPST_INPUTS) template.typ Marcin_Jurczak.pdf

clean:
	rm -rf Marcin_Jurczak.pdf $(SITE_DIR)
