<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# Verificación y Pruebas (`TESTING.es.md`) — `ops-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](TESTING.md) · **Español (Espejo 1:1)**

## Validación Offline bajo Regla Cero

Dado que `ops-11x-ecosystem` es un plano de control de gobernanza puro (`DOCS_ONLY`), la verificación se centra en la **integridad de la hoja de ruta viva Patrón A, paridad bilingüe EN↔ES, presupuestos de tokens IA, rechazo estricto de claves JSON duplicadas, presencia permanente de `## [Unreleased]` y ejecución Zero-Footprint `QA-LAB-11X-STD`** dentro de Docker efímero no-root fijado por digest (`--rm --restart=no --network none --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`):

```bash
make qa-all
```

O ejecutar la suite unitaria y el laboratorio embebido directamente con Docker Compose:

```bash
QA_UID="$(id -u)" QA_GID="$(id -g)" docker compose -f docker-compose.qa.yml run --rm -T qa-python \
  pytest -q --import-mode=importlib --tb=short -o cache_dir=/tmp/pytest-cache tests/test_control_plane.unit.py
QA_UID="$(id -u)" QA_GID="$(id -g)" docker compose -f docker-compose.qa.yml run --rm -T qa-lab \
  python3 tests/lab/run-lab.py --json
```

## Lista de Verificación

- **Hoja de Ruta Viva Patrón A:** `ROADMAP.md` y `ROADMAP.es.md` no contienen encabezados `## ✅` completados ni filas `| 100% |`.
- **Guarda de Changelog (`G1`):** `CHANGELOG.md` y `CHANGELOG.es.md` conservan `## [Unreleased]` de forma permanente.
- **Paridad Bilingüe (Spec 19):** Existen los `8/8` pares `*.md` / `*.es.md` con estructura equivalente de `H2`/`H3` y cero caracteres BiDi/Tag prohibidos por `SEC-17`.
- **Economía de Tokens (`QA-AI-TOKEN-ECON-01`):** `AGENTS.md <= 8192` B y `llms.txt <= 4096` B.
- **Laboratorio Embebido Offline (`QA-LAB-11X-STD`):** Los `4/4` escenarios (`virgin`, `nominal`, `degraded`, `trap`) aprueban con `forbid_silent_skip: true` y SHA-256 Zero-Footprint verificado.
