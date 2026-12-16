PY ?= python3
.PHONY: check test lint explorer strict
check: lint test
lint:      ; $(PY) -m harness.check
strict:    ; $(PY) -m harness.check --strict
test:      ; $(PY) -m pytest -q tests
explorer:  ; $(PY) explorer/build.py
