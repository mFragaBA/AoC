SHELL := /bin/bash

%:
	cp -r _TEMPLATE d$@
	python3 ./scrape_inputs.py 2026 $@ d$@
