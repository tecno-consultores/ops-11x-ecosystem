<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 📜 Global Ecosystem Changelog (`CHANGELOG.md`) — `ops-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](CHANGELOG.es.md)

All notable suite-level wave closures, cross-repo contract freezes, and governance milestones across the **Ops-11X Sovereign Infrastructure & Tooling Family** are documented here following [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.0] - 2026-12-23

### Added
- **Global Control Plane Bootstrap (`tecno-consultores/ops-11x-ecosystem`):** Established the `DOCS_ONLY` multi-repo governance control plane for all `13` repositories in the Ops-11X family (`ops-11x`, `HostGrid`, `mcp-proxmox-rest`, `mcp-mikrotik-rest`, `mcp-nginx-proxy-manager`, `mygit`, `5` Ground-Truth Labs, `ops-11x-website`, and this control plane) with 1:1 parity to `tecno-consultores/qa-11x-ecosystem` (`AGENTS.md`, `ROADMAP.{md,es.md}`, `CONTRACTS.{md,es.md}`, `docs/specs/ecosystem/`, `llms.txt <= 4 KB`, `tests/test_control_plane.unit.py`, `QA-LAB-11X-STD` embedded `4`-scenario offline lab, and read-only GitHub Actions CI).
- **Graduated Wave 0–1 (Ola 0 Consensus Hardening & 5 Ground-Truth Labs):**
  - Closed all `34` consensus hardening findings (`CONS-01..CONS-34`) across `ops-11x` (`v1.1.2`), `HostGrid` (`v0.3.2`), `mcp-proxmox-rest` (`v1.2.1`), `mcp-mikrotik-rest` (`v2.0.1`), and `mygit` (`v2.5.2`, promoted to `enterprise` tier).
  - Published `5` independent `QA-LAB-11X-STD` Ground-Truth Laboratories (`v1.0.0`, `32/32` scenarios PASS offline under Rule Zero): `ops-11x-lab` (`6/6`), `hostgrid-lab` (`7/7`), `mcp-proxmox-lab` (`6/6`), `mcp-mikrotik-lab` (`7/7`), and `mygit-lab` (`6/6`).

### Fixed
- **Ecosystem CI, Release & Launchpad Stabilization (`G1–G5`):**
  - `ops-11x` (`c88ce36`): restored `## [Unreleased]` in `CHANGELOG.{md,es.md}` (`QA-11X Enterprise CI` green).
  - `mcp-mikrotik-rest` (`7e32358`): pinned `playwright-core@1.65.2` + `@axe-core/playwright@4.14.1` in `devDependencies`, aligned `Dockerfile.qa` to `mcr.microsoft.com/playwright:v1.65.2-noble`, and migrated `qa-pack` to `pnpm pack` (`QA-11X Enterprise PR Gate` green).
  - `HostGrid` (`2764d9e` + `5ef1d44` **`v0.3.2`**): bind-mounted `-v "$TMP_DIR:$TMP_DIR"` in `scripts/integration-e2e.sh`, wired `HOSTGRID_AUDIT_HMAC_KEY` in `deploy/docker-compose.integration.yml`, published **GitHub Release `v0.3.2`** (`17` assets: static binaries, `.deb`/`.rpm`, CycloneDX 1.5 SBOM, `SHA256SUMS`), and published multi-arch Docker Hub `0.3.2` + `latest` images (`0 HIGH/CRITICAL` Trivy).
  - `mygit` (`0798c96` + Launchpad `f1491fa`): constructed synthetic secret test fixtures dynamically, added `--no-cov` to `make qa-integration` (`mutmut MSI = 90.49%`, `QA-11X Enterprise PR Gate` green), and synced `2.5.2-1` to Launchpad PPA `ppa:sinfallas/stuff`.
