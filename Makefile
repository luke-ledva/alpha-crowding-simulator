PYTHON ?= python
.PHONY: test lint types demo verify figures dashboard
test:
	$(PYTHON) -m pytest -q
lint:
	$(PYTHON) -m ruff check .
types:
	$(PYTHON) -m mypy src
demo:
	PYTHONPATH=src $(PYTHON) scripts/demo.py
verify:
	$(PYTHON) scripts/check_results.py
figures:
	$(PYTHON) scripts/figures.py
dashboard:
	$(PYTHON) -m streamlit run dashboard/app.py
