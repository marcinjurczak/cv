TYPST ?= typst
GDPR ?= true
PUBLIC ?= 0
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

.PHONY: all pdf site watch clean

all: pdf

pdf:
	$(TYPST) compile --font-path fonts $(TYPST_INPUTS) template.typ Marcin_Jurczak.pdf

site: pdf
	mkdir -p $(SITE_DIR)
	cp index.html Marcin_Jurczak.pdf $(SITE_DIR)/
	touch $(SITE_DIR)/.nojekyll

watch:
	$(TYPST) watch --font-path fonts $(TYPST_INPUTS) template.typ Marcin_Jurczak.pdf

clean:
	rm -rf Marcin_Jurczak.pdf $(SITE_DIR)
