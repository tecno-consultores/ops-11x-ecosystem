<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Master Ecosystem Living Roadmap (`ROADMAP.md`) — `ops-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](ROADMAP.es.md)

**Scope:** Global acyclic coordination queue across the Ops-11X Sovereign Infrastructure & Tooling Family (`Wave 0–3` and `Wave 4.1–4.2` — Ola 0 consensus hardening, Simplified Hybrid Delivery Stack `v2.0.0` / `v2.1.2`, `8/8` Ground-Truth Labs `85/85` scenarios PASS offline, deterministic Pre-Release Anti-Regression Guard `G1–G5` + `LIC-ISO`, Chained Offline Federation E2E, `mcp-proxmox-rest v3.2.0` PDM 1.0 GA + Guest Blueprints & Pre-Delete Tombstones ADR-0010 + `mcp-proxmox-lab v1.5.0`, `mcp-dockerhub-rest v1.3.0` OCI v1.1 SBOM/Multi-Registry + `mcp-dockerhub-lab v1.2.0`, `mcp-mikrotik-rest v3.1.1` + `mcp-mikrotik-lab v1.2.1`, `mcp-nginx-proxy-manager v1.3.0`, `mygit v2.6.1`, `midocker 0.2.2-1`, `ops-11x-lab v1.2.1`, and `myapt v0.2.2` — graduated to [CHANGELOG.md](CHANGELOG.md)).  
**Active Wave:** `Wave 4` (`Milestone 4 / v2.2.0` — Upstream GA Adoption & Ecosystem Maintenance Queue, `67%`)  
**Next Step in Queue:** Complete Step `4.3` (track upstream `NPM v2.18+`/`v3` GA OpenAPI schemas and `RouterOS 7.22+` REST refinements) and keep `G1–G5` + Chained Federation E2E green across future releases.  
**Contracts Registry:** [CONTRACTS.md](CONTRACTS.md) · **Suite History:** [CHANGELOG.md](CHANGELOG.md) · **Cross-Repo Specs:** [docs/specs/ecosystem/README.md](docs/specs/ecosystem/README.md)

> **LIVING ROADMAP POLICY (Pattern A — Standard QA-11X):**
> 1. This file tracks **only active (`🚧 In Progress`) and planned (`⏳ Pending`) ecosystem waves**. Granular implementation tasks remain inside each repository's own `ROADMAP.{md,es.md}`.
> 2. Once a wave reaches final publication and complete delivery, summarize the suite-level release in [CHANGELOG.md](CHANGELOG.md) (and `CHANGELOG.es.md`) and graduate it out of `ROADMAP.{md,es.md}`.

---

## 🧭 Current Status Snapshot

| Dimension | Current State |
| :--- | :--- |
| **Graduated Baseline (`v2.2.0`)** | All `Wave 0–3` and `Wave 4.1–4.2` milestones published and certified across `17` live repositories (`ops-11x v2.1.2` + `base-ops-11x:2.1.1`, `myapt v0.2.2`, `HostGrid v0.3.3`, `mcp-proxmox-rest v3.2.0` [`30` tools, PDM 1.0 GA + Guest Blueprints ADR-0010] + `mcp-proxmox-lab v1.5.0` [`9/9`], `mcp-mikrotik-rest v3.1.1` + `mcp-mikrotik-lab v1.2.1`, `mcp-nginx-proxy-manager v1.3.0`, `mcp-dockerhub-rest v1.3.0`, `mygit v2.6.1`, `midocker 0.2.2-1`, `8/8` Ground-Truth Labs `85/85` offline PASS, `scripts/pre_release_guard.py`, and `tests/test_federation_e2e.unit.py`). |
| **Active Wave** | `Wave 4` (`Milestone 4 / v2.2.0`) — Steps `4.1` (PDM 1.0 GA + `v3.2.0` Guest Blueprints/Pre-Delete Tombstones) & `4.2` (OCI v1.1 SBOM diffing + opt-in multi-registry) completed and published; Step `4.3` awaiting upstream NPM `v2.18+`/`v3` GA & RouterOS `7.22+` (`67%`). |
| **Frozen Wave 3 & 2 Invariants** | `midocker 0.2.2-1`, `myapt` DEB822 native bootstrap (`0` `software-properties-common`), `mcp-proxmox-rest` (`2.2.0` → `v3.2.0`), `ops-11x` (`2.0.0` → `v2.1.2`), `G1–G5` pre-release guard, and `0` cross-license runtime coupling (`MIT` ↔ `GPL-3.0-only` ↔ `GPL-2.0-only`). |

---

## 📊 Active & Planned Ecosystem Waves

| Milestone | Wave Name | Priority & Cross-Repo Dependencies | Status | Progress |
| :--- | :--- | :--- | :---: | :---: |
| **Milestone 4** | Wave 4 (`v2.2.0`) — Upstream GA Integrations & Continuous Ecosystem Hardening | P2 · Depends on Wave 2 & Wave 3 (`v2.0.0`, graduated) and upstream vendor GA APIs | 🚧 In Progress | 67% |

---

## 🚧 Milestone 4: Wave 4 (`v2.2.0`) — Upstream GA Adoption & Maintenance Queue

**Priority:** P2 | **Dependencies:** Wave 2 & Wave 3 (`v2.0.0`, graduated).  
**Verifiable Exit Criteria:** Every upstream-gated capability enters via an approved EARS (`REQ-NNN`) spec, satisfies `scripts/pre_release_guard.py` (`G1–G5` + `LIC-ISO`), preserves `8/8` Ground-Truth Lab offline parity, and keeps `QA-GIT-GATE-01` human release gating intact.

- [x] **Step 1 (`4.1`) — Proxmox PDM 1.0 GA & Guest Blueprints / Pre-Delete Tombstones (`mcp-proxmox-rest v3.1.0` → `v3.2.0` + `mcp-proxmox-lab v1.4.0` → `v1.5.0`):** Promoted read-only PDM 1.0 GA federation (`PDMAPIToken`, `/api2/json/{remotes,resources,ceph,sdn}`, `REQ-124..REQ-126`, Scenario `08-pdm-1-ga-federation`) and expanded to `30` tools in `v3.2.0` (`ADR-0010`, `REQ-127..REQ-135`: `proxmox_export_guest_blueprint` `proxmox_guest_manifest v1.0` in `PROXMOX_MANIFEST_DIR`, PBS-agnostic `decommission_gate`, `proxmox_provision_guest` `export_manifest`, `proxmox_diff_config` guest drift, zero guest `DELETE`), published live on GitHub Releases + npmjs + Official MCP Registry and certified with Scenario `09-guest-blueprints-and-predelete` (`9/9` PASS; `85/85` family total).
- [x] **Step 2 (`4.2`) — OCI v1.1 SBOM/Attestation Diffing & Opt-In Multi-Registry (`mcp-dockerhub-rest v1.3.0` + `mcp-dockerhub-lab v1.2.0`):** Added read-only `hub_diff_sbom_attestations` (`37` tools, CycloneDX/SPDX/DSSE `<= 2 MiB`) and strictly opt-in `DOCKERHUB_OCI_EXTRA_REGISTRIES` (`GHCR`/`Zot`/`Harbor` with SSRF-safe Bearer realm validation, `REQ-031..REQ-033`) published live and certified with Scenario `07-sbom-diff-and-optin-oci-v11` (`7/7` PASS).
- [ ] **Step 3 (`4.3`) — Upstream API Schema Tracking (`mcp-nginx-proxy-manager` & `mcp-mikrotik-rest`):** Refresh pinned OpenAPI / RouterOS v7 schemas as upstream minor releases ship (`NPM v2.18+`/`v3` GA — latest stable verified `v2.17.1`; `RouterOS 7.22+` REST refinements).

---

## 🗑️ Legacy Deprecation Registry (`REQ-ECO-009`)

| Legacy Package / Mechanism | Status | Superseded By (Wave 3 Canonical) |
| :--- | :---: | :--- |
| **`precicd` (`inicio -i instalar`)** | **Deprecated** *(new Ops-11X deployments)* | Native DEB822 bootstrap → `myapt` + `midocker` + `ops-11x-target-host` / `ops-11x-runner-host` |
| **`cicd` (`deploy` / `rundeploy` / `expect`)** | **Deprecated** *(new Ops-11X deployments)* | `ops-11x` GitLab CI (`standalone`/`include`) & GitHub Actions CD → `ops-11x-deploy-gate` (SSH `ForceCommand`) |
| **Ansible / Semaphore (`blueprints/ansible-semaphore/`, `bpg/proxmox`)** | **Retired (`ops-11x v2.0.0`)** | `mcp-proxmox-rest` (`v2.2.0` → `v3.2.0`) + cloud-only AWS/Azure OpenTofu + `.deb` roles (`ops-11x-target-host`, `ops-11x-runner-host`) |
| **`software-properties-common` / `add-apt-repository`** | **Retired (Wave 3)** | Native APT DEB822 (`/etc/apt/sources.list.d/sinfallas-stuff.sources` + `/etc/apt/keyrings/sinfallas-stuff.asc`) + `myapt` |
