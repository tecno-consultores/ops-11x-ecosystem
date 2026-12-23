<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# EARS Specification: Ops-11X Ecosystem Control Plane & Release Parity (`SPEC-OPS-ECOSYSTEM-WAVE2`)

- **Status:** APPROVED
- **Origin:** FORWARD
- **Scope:** `ops-11x-ecosystem`, `ops-11x`, `HostGrid`, `mcp-proxmox-rest`, `mcp-mikrotik-rest`, `mcp-nginx-proxy-manager`, `mygit`, `5+1` Ground-Truth Labs, `ops-11x-website`

## Requirements (EARS)

- **REQ-ECO-001 (Ubiquitous):** The `ops-11x-ecosystem` control plane SHALL maintain `8/8` bilingual EN/ES governance document pairs (`README`, `ROADMAP`, `CONTRACTS`, `CHANGELOG`, `TESTING`, `SECURITY`, `CONTRIBUTING`, `CODE_OF_CONDUCT`), `AGENTS.md <= 8192` bytes, and `llms.txt <= 4096` bytes.
- **REQ-ECO-002 (Ubiquitous):** Every repository in the Ops-11X family SHALL preserve a `## [Unreleased]` heading above the latest release entry in `CHANGELOG.{md,es.md}` (`G1`).
- **REQ-ECO-003 (Event-Driven):** WHEN a sibling repository updates a pinned `sinfallas/base-*` QA image digest, the repository SHALL verify all downstream CI stages (`qa-e2e`, `qa-pack`, `qa-bats`, `qa-integration`, `qa-mutation`, `test-e2e-stack`) inside serialized non-root ephemeral Docker before tagging (`G2`, `G3`, `G4`).
- **REQ-ECO-004 (Event-Driven):** WHEN a repository shipping Ubuntu `.deb` packages via `ppa:sinfallas/stuff` cuts a runtime release, the operator SHALL synchronize the corresponding Launchpad Git mirror (`bzr/*`) preserving Ubuntu `24.04` packaging compatibility (`G5`).
- **REQ-ECO-005 (Unwanted):** IF an integration between an `MIT` repository (`ops-11x`, `mcp-*`), a `GPL-3.0-only` repository (`HostGrid`), or a `GPL-2.0-only` peer (`mygit`) attempts to import runtime code across license boundaries, THEN the governance review SHALL reject the change and enforce artifact-only JSON/SARIF/CLI contracts.
- **REQ-ECO-006 (Ubiquitous):** Every operational product in the Ops-11X family (`6/6`) SHALL be paired with an independent `QA-LAB-11X-STD` Ground-Truth Lab running under `--network none --read-only --cap-drop=ALL`, emitting compact ANSI-free `--json <= 2 KB` on `PASS`, and verifying Zero-Footprint SHA-256.

## Out of Scope

- Storing runtime application source code or duplicating per-repository granular checklists inside `ops-11x-ecosystem`.
- Editing tracked files inside `tecno-consultores/docs-11x` directly from sibling sessions (all updates go through `docs-11x/propuestas/`).
- Automated `git push`, `npm publish`, `uv publish`, `docker push`, or `.deb` publishing inside GitHub Actions (`QA-GIT-GATE-01`).
