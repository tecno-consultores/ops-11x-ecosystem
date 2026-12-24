<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 📐 Cross-Repo EARS Specifications (`docs/specs/ecosystem/`)

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](README.es.md)

## Authoring Policy (`qa-11x-spec-driven`)

- **Cross-Repo Features (`2+` repositories):** Author `APPROVED` EARS specifications (`REQ-NNN`) under `docs/specs/ecosystem/<wave>-<slug>.spec.md` before writing code across sibling repositories.
- **Single-Repo Features:** Author `APPROVED` EARS specifications inside the owning repository at `<repo>/docs/specs/features/<slug>.spec.md`.
- **Just-In-Time Discipline:** Author specs strictly for the **active Wave**, preserving MIT / GPL-3.0-only / GPL-2.0-only license boundaries.

## Active Specifications Index

| Spec ID | File | Scope (Repos) | Wave | Status |
| :--- | :--- | :--- | :---: | :---: |
| `SPEC-OPS-ECOSYSTEM-WAVE2` | [`wave2-control-plane-and-release-parity.spec.md`](wave2-control-plane-and-release-parity.spec.md) | All Ops-11X family repos (`ops-11x-ecosystem`, products, labs, `ops-11x-website`) | Wave 2 (`v1.1.0`) | 🚧 ACTIVE (`1/4` Steps Complete) |
| `SPEC-OPS-ECOSYSTEM-WAVE3` | [`wave3-simplified-hybrid-delivery-and-agent-ops.spec.md`](wave3-simplified-hybrid-delivery-and-agent-ops.spec.md) | `midocker`, `mcp-proxmox-rest` (`v2.2.0`), `ops-11x` (`v2.0.0`), `myapt` (`v0.1.0`), Launchpad mirrors, `ops-11x-ecosystem`, `docs-11x` inbox | Wave 3 (`v2.0.0`) | 🚧 ACTIVE (`5/6` Steps Certified Locally) |
