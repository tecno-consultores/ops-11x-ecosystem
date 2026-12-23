<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# Verification & Testing (`TESTING.md`) — `ops-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](TESTING.es.md)

## Rule Zero Offline Validation

Because `ops-11x-ecosystem` is a pure governance Control Plane (`DOCS_ONLY`), verification focuses on **Pattern A living roadmap integrity, bilingual EN↔ES parity, AI token budgets, strict JSON duplicate-key rejection, `## [Unreleased]` changelog enforcement, and `QA-LAB-11X-STD` zero-footprint execution** inside pinned non-root ephemeral Docker (`--rm --restart=no --network none --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`):

```bash
make qa-all
```

Or run the control-plane unit suite and embedded laboratory directly via Docker Compose:

```bash
QA_UID="$(id -u)" QA_GID="$(id -g)" docker compose -f docker-compose.qa.yml run --rm -T qa-python \
  pytest -q --import-mode=importlib --tb=short -o cache_dir=/tmp/pytest-cache tests/test_control_plane.unit.py
QA_UID="$(id -u)" QA_GID="$(id -g)" docker compose -f docker-compose.qa.yml run --rm -T qa-lab \
  python3 tests/lab/run-lab.py --json
```

## Validation Checklist

- **Pattern A Living Roadmap:** `ROADMAP.md` and `ROADMAP.es.md` contain zero completed `## ✅` headings and zero `| 100% |` rows.
- **Changelog Guard (`G1`):** `CHANGELOG.md` and `CHANGELOG.es.md` preserve `## [Unreleased]` permanently.
- **Bilingual Parity (Spec 19):** All `8/8` `*.md` / `*.es.md` pairs exist, share matching `H2`/`H3` structure, and contain zero `SEC-17` BiDi/Unicode-tag characters.
- **Token Economy (`QA-AI-TOKEN-ECON-01`):** `AGENTS.md <= 8192` B and `llms.txt <= 4096` B.
- **Embedded Offline Lab (`QA-LAB-11X-STD`):** `4/4` scenarios (`virgin`, `nominal`, `degraded`, `trap`) pass with `forbid_silent_skip: true` and verified Zero-Footprint SHA-256.
