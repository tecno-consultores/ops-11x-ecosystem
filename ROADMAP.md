<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Master Ecosystem Living Roadmap (`ROADMAP.md`) — `ops-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](ROADMAP.es.md)

**Scope:** Global acyclic coordination queue across all `13` repositories of the Ops-11X Sovereign Infrastructure & Tooling Family (`Ola 0` hardening, `5/5` Ground-Truth Labs, CI stabilization, `HostGrid v0.3.2` release, and Launchpad `mygit 2.5.2-1` sync graduated to [CHANGELOG.md](CHANGELOG.md)).  
**Active Wave:** `Wave 2` (`Milestone 2 / v1.1.0` — Complete 6th Ground-Truth Lab, Ecosystem Release Parity Guard & Cross-Repo E2E Federation Drill)  
**Next Step in Queue:** **Step 5 (`2.1`) — `mcp-nginx-proxy-manager-lab` Ground-Truth Laboratory (`v1.0.0`)**  
**Contracts Registry:** [CONTRACTS.md](CONTRACTS.md) · **Suite History:** [CHANGELOG.md](CHANGELOG.md) · **Cross-Repo Specs:** [docs/specs/ecosystem/README.md](docs/specs/ecosystem/README.md)

> **LIVING ROADMAP POLICY (Pattern A — Standard QA-11X):**
> 1. This file tracks **only active (`🚧 In Progress`) and planned (`⏳ Pending`) ecosystem waves**. Granular implementation tasks remain inside each repository's own `ROADMAP.{md,es.md}`.
> 2. Once a wave reaches `100%`, summarize the suite-level release in [CHANGELOG.md](CHANGELOG.md) (and `CHANGELOG.es.md`) and graduate it out of `ROADMAP.{md,es.md}`.
> 3. **Delivered History (`Wave 0–1`: Ola 0 Hardening `CONS-01..34`, `5/5` Ground-Truth Labs `32/32` PASS, CI Stabilization across all repos, `HostGrid v0.3.2` GitHub Release + multi-arch Docker Hub, `mygit 2.5.2-1` Launchpad PPA sync):** Permanently preserved in [CHANGELOG.md](CHANGELOG.md).

---

## 🧭 Current Status Snapshot

| Dimension | Current State |
| :--- | :--- |
| **Active Wave** | `Wave 2` (`Milestone 2 / v1.1.0`) — `1/4` steps completed (Control Plane `ops-11x-ecosystem` bootstrapped); `3` steps planned. |
| **Overall Progress** | `Wave 0–1` (`Ola 0` + `5` Labs + CI/Release Stabilization) **`100%` Certified & Graduated** to [CHANGELOG.md](CHANGELOG.md); `Wave 2` at **`25%`** (`1/4` steps). |
| **Next Recommended Step** | Author and certify **Step 5 (`2.1`)**: dedicated `tecno-consultores/mcp-nginx-proxy-manager-lab` (`v1.0.0`, `QA-LAB-11X-STD`, `6+` offline scenarios) to bring Ground-Truth Lab coverage to `6/6` operational products. |
| **Live Artifacts Published** | `ops-11x v1.1.2` (PyPI + npmjs + MCP Registry + Docker Hub `base-ops-11x:1.1.2` + Launchpad `1.1.0-1`), `HostGrid v0.3.2` (GitHub Release `17` assets + Docker Hub multi-arch `server/web/relay:0.3.2`), `mcp-proxmox-rest v1.2.1` (npmjs + MCP Registry), `mcp-mikrotik-rest v2.0.1` (npmjs + MCP Registry), `mcp-nginx-proxy-manager v1.0.0` (npmjs + MCP Registry), `mygit v2.5.2` (PyPI + GitHub Release + Launchpad `2.5.2-1`), `5/5` `*-lab v1.0.0`, `ops-11x-website v1.1.0`. |

---

## 📊 Active & Planned Ecosystem Waves

| Milestone | Wave Name | Priority & Cross-Repo Dependencies | Status | Progress |
| :--- | :--- | :--- | :---: | :---: |
| **Milestone 2** | Wave 2 (`v1.1.0`) — 6th Ground-Truth Lab (`NPM MCP`), Ecosystem Pre-Release Parity Guard & Offline Federation E2E | P1 · Depends on Wave 0–1 (graduated) | 🚧 In Progress | 25% |
| **Milestone 3** | Wave 3 (`v1.2.0`) — Unified `ops-11x` Fleet Digest Rotation, `base-ops-11x` Runner Payload Refresh & Multi-Repo Health Observatory | P2 · Depends on Milestone 2 | ⏳ Pending | 0% |

---

## 🚧 Milestone 2: Wave 2 (`v1.1.0`) — Complete Lab Coverage & Release Parity

**Priority:** P1 | **Steps:** `5–8` (`1/4` completed) | **Depends On:** Wave 0–1 (graduated).  
**Verifiable Exit Criteria:** `6/6` operational products own an independent `QA-LAB-11X-STD` Ground-Truth Lab (`--network none`, `--json <= 2 KB`, `0` ANSI, Zero-Footprint); pre-release parity checks verify `## [Unreleased]`, full tracked secret scan, and lockfile/base-image alignment; offline Federation E2E certifies `mcp-proxmox-rest` → `HostGrid` → `ops-11x` SARIF 2.1.0 end-to-end with zero live credentials.

- [x] **Step 5a (`2.0`) — Bootstrap `ops-11x-ecosystem` Global Control Plane (`tecno-consultores/ops-11x-ecosystem` `v1.0.0`):** Established `AGENTS.md`, `ROADMAP.{md,es.md}`, `CONTRACTS.{md,es.md}`, `CHANGELOG.{md,es.md}`, cross-repo EARS spec index, Rule Zero offline control-plane unit/lab suite, and read-only GitHub Actions CI.
- [ ] **Step 5b (`2.1`) — `mcp-nginx-proxy-manager-lab` Ground-Truth Lab (`tecno-consultores/mcp-nginx-proxy-manager-lab` `v1.0.0`):** Deliver `6+` offline trimodal/adversarial scenarios (Virgin, Nominal, SSRF/DNS-pinning trap, Safe Mode rollback, RBAC/JWT scope enforcement, SEC-17 prompt neutralization) with 1:1 parity to `mcp-mikrotik-lab` and `mcp-proxmox-lab`.
- [ ] **Step 6 (`2.2`) — Pre-Release Anti-Regression Guard (`ops-11x-ecosystem` + `6` product repos):** Codify deterministic pre-release parity checks preventing `## [Unreleased]` stripping, clean-checkout secret-scan regressions, unmounted `/tmp` E2E bind mounts, and stale `base-node-ionic`/`base-python-uv` digests across CI workflows and Launchpad `bzr/*` mirrors.
- [ ] **Step 7 (`2.3`) — Chained Offline Federation E2E (`mcp-proxmox-rest` → `HostGrid` → `ops-11x`):** Certify an offline host-orchestrated E2E fixture validating Proxmox Federation Bundle v1 (`.federation.json` + `.sha256`) ingestion into HostGrid and HostGrid SARIF 2.1.0 consumption by `ops-11x` with `0` live credentials and `0` runtime code coupling across MIT/GPL boundaries.

---

## ⏳ Milestone 3: Wave 3 (`v1.2.0`) — Fleet Digest Rotation & Payload Refresh

**Priority:** P2 | **Steps:** `9–10` (`0/2` completed) | **Depends On:** Milestone 2.  
**Verifiable Exit Criteria:** `ops-11x-runner-host` Launchpad `.deb` payload rotates `config.toml.template` to `sinfallas/base-ops-11x:1.1.2` (`sha256:ff909ad9...`); all `13` repositories sync pinned `sinfallas/*` digests via `qa-11x-fleet-sync`; `ops-11x-website` and `docs-11x` reflect the complete 13-repo matrix.

- [ ] **Step 9 (`3.1`) — Refresh `ops-11x-runner-host` Launchpad Payload (`1.1.2-1`):** Update `packaging/deb-payloads/ops-11x-runner-host/` (`config.toml.template` digest + `MANIFEST.json`) and sync to Launchpad `bzr/ops-11x-runner-host` once `ops-11x` cuts its next payload release.
- [ ] **Step 10 (`3.2`) — Coordinated Base-Image Digest Sync & Portal Parity:** Run `qa-11x-fleet-sync` verification across all `13` Ops-11X repositories, reconcile `@sinfallas/mcp-qa-11x` scripts where appropriate, and mirror live metrics onto `ops-11x-website` and `docs-11x` (via `propuestas/`).
