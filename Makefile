# SPDX-License-Identifier: MIT
# Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores)
# Canonical Rule Zero Makefile for ops-11x-ecosystem (Control Plane Governance & Contracts).

.PHONY: help qa-lint qa-unit qa-lab qa-all qa-clean clean

COMPOSE_FILE ?= docker-compose.qa.yml
PROJECT_DIR ?= $(CURDIR)
QA_UID ?= $(shell id -u)
QA_GID ?= $(shell id -g)
export QA_UID QA_GID
export COMPOSE_PARALLEL_LIMIT := 1

help:
	@echo "ops-11x-ecosystem — Rule Zero Ephemeral Docker Targets:"
	@echo "  make qa-lint  - Run ruff check/format and mypy --strict on control-plane tests & lab"
	@echo "  make qa-unit  - Run Pytest control-plane contract & bilingual parity suite"
	@echo "  make qa-lab   - Run QA-LAB-11X-STD embedded offline laboratory (scenarios 01..04)"
	@echo "  make qa-all   - Run qa-lint + qa-unit + qa-lab serially"
	@echo "  make qa-clean - Purge Level-1 technical caches"

qa-lint:
	@echo "🔍 [qa-lint] Control-plane Python lint (ruff + mypy --strict)..."
	@docker compose --project-directory "$(PROJECT_DIR)" -f "$(COMPOSE_FILE)" run --rm -T -u "$(QA_UID):$(QA_GID)" qa-python bash -euo pipefail -c '\
		ruff check scripts/ tests/ && \
		ruff format --check scripts/ tests/ && \
		mypy --strict --cache-dir=/tmp/mypy-cache scripts/pre_release_guard.py tests/test_control_plane.unit.py tests/test_federation_e2e.unit.py tests/lab/run-lab.py'
	@echo "✅ [qa-lint] 0 errors."

qa-unit:
	@echo "🧪 [qa-unit] Control-plane Pytest suite..."
	@docker compose --project-directory "$(PROJECT_DIR)" -f "$(COMPOSE_FILE)" run --rm -T -u "$(QA_UID):$(QA_GID)" qa-python \
		pytest -q --import-mode=importlib --tb=short -o cache_dir=/tmp/pytest-cache tests/test_control_plane.unit.py tests/test_federation_e2e.unit.py
	@echo "✅ [qa-unit] Control-plane contracts verified."

qa-lab:
	@echo "🔬 [qa-lab] QA-LAB-11X-STD offline laboratory..."
	@docker compose --project-directory "$(PROJECT_DIR)" -f "$(COMPOSE_FILE)" run --rm -T -u "$(QA_UID):$(QA_GID)" qa-lab \
		python3 tests/lab/run-lab.py --json
	@echo "✅ [qa-lab] Embedded control-plane lab certified."

qa-all: qa-lint qa-unit qa-lab
	@echo "✅ [ops-11x-ecosystem] All control-plane checks PASSED."

qa-clean:
	@docker compose --project-directory "$(PROJECT_DIR)" -f "$(COMPOSE_FILE)" down --remove-orphans >/dev/null 2>&1 || true
	@rm -rf .pytest_cache .ruff_cache .mypy_cache

clean: qa-clean
