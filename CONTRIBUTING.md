<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🤝 Contributing to `ops-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](CONTRIBUTING.es.md)

Thank you for contributing to the **Ops-11X Ecosystem Control Plane** (`tecno-consultores/ops-11x-ecosystem`). This repository coordinates wave ordering, frozen cross-repo contracts, MIT/GPL license isolation, EARS specifications, and suite-level release history across all `13` repositories of the Ops-11X family.

---

## 1. Strict Repository Boundaries

- **Governance Only (`DOCS_ONLY`):** Never add runtime application code, duplicated per-repository task checklists (owned by each sibling repo's `ROADMAP.{md,es.md}`), or end-user documentation (owned by `tecno-consultores/docs-11x` via `propuestas/` and `tecno-consultores/ops-11x-website`).
- **AI Coding Agents:** Autonomous agents working across the multi-root workspace must follow [AGENTS.md](AGENTS.md).

## 2. How to Propose Changes

1. **Wave & Contract Updates:** Keep [ROADMAP.md](ROADMAP.md), [CONTRACTS.md](CONTRACTS.md), and [CHANGELOG.md](CHANGELOG.md) synchronized with their 1:1 Spanish mirrors (`*.es.md`) and always preserve `## [Unreleased]` in both changelogs (`G1`).
2. **Cross-Repo EARS Specifications (`2+` Repos):** Draft new cross-repo specs under [docs/specs/ecosystem/](docs/specs/ecosystem/README.md) with `Status: DRAFT`, `Origin: FORWARD`, measurable `REQ-NNN` clauses, and an `Out of Scope` section before coding in sibling repos.
3. **Bilingual Parity & Security (`SEC-06`):** Every human-facing `*.md` document requires a 1:1 `*.es.md` mirror with reciprocal language banners in lines `1–10`, matching `H2`/`H3` counts, zero `SEC-17` BiDi/tag characters, and zero secrets or local host paths.
4. **Local Sovereignty (`QA-GIT-GATE-01`):** Use Conventional Commits in English (`docs(ecosystem): ...`, `docs(specs): ...`). Never add deploy, auto-publish, or write-back CI workflows.

## 3. Mandatory Offline Validation (Rule Zero)

Before opening a Pull Request or finalizing a local commit, run the pinned offline non-root Docker verification suite documented in [TESTING.md](TESTING.md):

```bash
make qa-all
```

## 4. Code of Conduct & Security

- All participants must abide by our [Code of Conduct](CODE_OF_CONDUCT.md).
- Report security issues privately following [SECURITY.md](SECURITY.md) rather than opening public issues.
