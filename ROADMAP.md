<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Master Ecosystem Living Roadmap (`ROADMAP.md`) — `ops-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](ROADMAP.es.md)

**Scope:** Global acyclic coordination queue across the Ops-11X Sovereign Infrastructure & Tooling Family (`Wave 0–1`: Ola 0 hardening, `5/5` Ground-Truth Labs, CI stabilization, `HostGrid v0.3.2` release, and Launchpad `mygit 2.5.2-1` sync graduated to [CHANGELOG.md](CHANGELOG.md)).  
**Active Waves:** `Wave 3` (`Milestone 3 / v2.0.0` — Simplified Hybrid Delivery Stack & End-to-End AI-Agent Deployment, `5/6` steps locally certified awaiting operator publish authorization) & `Wave 2` (`Milestone 2 / v1.1.0` — 6th Ground-Truth Lab & Chained Federation E2E)  
**Next Step in Queue:** **Operator-authorized remote push/publish gate for Wave 3 (`QA-GIT-GATE-01`)**, then **Step 5b (`2.1`) — `mcp-nginx-proxy-manager-lab` (`v1.0.0`)**  
**Contracts Registry:** [CONTRACTS.md](CONTRACTS.md) · **Suite History:** [CHANGELOG.md](CHANGELOG.md) · **Cross-Repo Specs:** [docs/specs/ecosystem/README.md](docs/specs/ecosystem/README.md)

> **LIVING ROADMAP POLICY (Pattern A — Standard QA-11X):**
> 1. This file tracks **only active (`🚧 In Progress`) and planned (`⏳ Pending`) ecosystem waves**. Granular implementation tasks remain inside each repository's own `ROADMAP.{md,es.md}`.
> 2. Once a wave reaches final publication and `100%` completion, summarize the suite-level release in [CHANGELOG.md](CHANGELOG.md) (and `CHANGELOG.es.md`) and graduate it out of `ROADMAP.{md,es.md}`.

---

## 🧭 Current Status Snapshot

| Dimension | Current State |
| :--- | :--- |
| **Active Wave (Priority)** | `Wave 3` (`Milestone 3 / v2.0.0`, `SPEC-OPS-ECOSYSTEM-WAVE3`) — `5/6` acyclic steps certified locally (`midocker 0.2.0-1`, `mcp-proxmox-rest v2.2.0` + `mcp-proxmox-lab 7/7`, `ops-11x v2.0.0` + `ops-11x-lab 7/7` + Launchpad `.deb` `2.0.0-1`, `myapt v0.1.0` PPA parity, `ops-11x-ecosystem` & `docs-11x` proposal); awaiting human `QA-GIT-GATE-01` remote push/publish approval. |
| **Parallel Wave** | `Wave 2` (`Milestone 2 / v1.1.0`) — `1/4` steps completed; `3` steps planned (`mcp-nginx-proxy-manager-lab`, pre-release parity guard, chained offline Federation E2E). |
| **Verified Wave 3 Local Artifacts** | `midocker 0.2.0-1` (Launchpad mirror), `mcp-proxmox-rest v2.2.0` (`29` tools, `proxmox_provision_guest`), `mcp-proxmox-lab v1.1.0` (`7/7` PASS), `ops-11x v2.0.0` (`9` tools, `verify-deploy`, cloud-only OpenTofu, zero Ansible, GitHub Actions CD, standalone GitLab CI, `base-ops-11x:2.0.0`), `ops-11x-lab v1.1.0` (`7/7` PASS), `ops-11x-{target,runner}-host 2.0.0-1` (Launchpad mirrors), `myapt v0.1.0` (`ppa:sinfallas/stuff`). |

---

## 📊 Active & Planned Ecosystem Waves

| Milestone | Wave Name | Priority & Cross-Repo Dependencies | Status | Progress |
| :--- | :--- | :--- | :---: | :---: |
| **Milestone 3** | Wave 3 (`v2.0.0`) — Simplified Hybrid Delivery Stack & End-to-End AI-Agent Deployment (`REQ-ECO-007..012`) | P0 · Acyclic graph: `midocker` → `mcp-proxmox-rest` → `ops-11x` + mirrors → `myapt` parity → `ops-11x-ecosystem` & `docs-11x` | 🚧 In Progress | 83% |
| **Milestone 2** | Wave 2 (`v1.1.0`) — 6th Ground-Truth Lab (`NPM MCP`), Ecosystem Pre-Release Parity Guard & Offline Federation E2E | P1 · Depends on Wave 0–1 (graduated) | 🚧 In Progress | 25% |

---

## 🚧 Milestone 3: Wave 3 (`v2.0.0`) — Simplified Hybrid Delivery Stack (`REQ-ECO-007`)

**Priority:** P0 | **Steps:** `1–6` (`5/6` locally certified) | **Spec:** [`SPEC-OPS-ECOSYSTEM-WAVE3`](docs/specs/ecosystem/wave3-simplified-hybrid-delivery-and-agent-ops.spec.md).  
**Acyclic Dependency Order:** `1. midocker` → `2. mcp-proxmox-rest v2.2.0` → `3. ops-11x v2.0.0` + mirrors → `4. myapt Launchpad parity` → `5. ops-11x-ecosystem & docs-11x proposal` → `6. Operator-authorized publish/push gate`.

- [x] **Step 1 (`3.1`) — `midocker` (`0.2.0-1`, `SPEC-MIDOCKER-11X`):** Kept `docker-model-plugin`, `cagent`, and `docker-sbx` in `Depends:`; decoupled `Pre-Depends:` from `precicd`; hardened `debian/postinst`; migrated to `debhelper-compat (= 13)`, `Standards-Version: 4.7.0`, and `Rules-Requires-Root: no` (`0` `lintian` warnings/errors offline).
- [x] **Step 2 (`3.2`) — `mcp-proxmox-rest` (`v2.2.0`) + `mcp-proxmox-lab` (`v1.1.0`, `SPEC-V220-CURATED-GUEST-PROVISIONING`):** Added `proxmox_provision_guest` (`29` tools, `PVEAPIToken` only, official Ubuntu 26.04 templates/images, Safe Mode v2 + `PlanStore`, Docker-LXC stopped handoff with `manual_next_step`, `pbs_backup_coverage`, ADR-0009, `80.66%` Stryker MSI, `7/7` offline lab PASS).
- [x] **Step 3 (`3.3`) — `ops-11x` (`v2.0.0`) + `ops-11x-lab` (`v1.1.0`) + Launchpad Mirrors (`2.0.0-1`, `SPEC-V200-SIMPLIFIED-HYBRID-STACK`):** Retired Ansible/Semaphore and `bpg/proxmox`; retained cloud-only AWS/Azure OpenTofu with native DEB822 `cloud-init`; slimmed `base-ops-11x:2.0.0` (`13` binaries); expanded `ops-11x-{target,runner}-host` (`2.0.0-1`, 1-LXC LAN Runner Hub, `glrt-*`); added GitHub Actions CD workflows, standalone GitLab CI, `ops-11x verify-deploy`, `verify_live_deployment` (`9` MCP tools), `contracts/v2.0.0-freeze.json`, ADR-0002, and `7/7` offline lab PASS.
- [x] **Step 4 (`3.4`) — `myapt` (`v0.1.0`) Launchpad PPA Parity:** Reflected live Launchpad PPA `ppa:sinfallas/stuff` (`0.1.0-1`) native DEB822 bootstrap across `README`, `CONTRACTS`, `ROADMAP`, and cloud-init templates (zero `software-properties-common` / `add-apt-repository`).
- [x] **Step 5 (`3.5`) — `ops-11x-ecosystem` Wave 3 Governance & `docs-11x` Proposal:** Updated all `8/8` EN/ES governance pairs, ownership & deprecation registries, AI-agent toolchain readiness checklist (`mygit`, `gh`, `glab`, `tofu`, active MCPs), and dropped consolidated EN/ES `SEC-06` proposal into `docs-11x/propuestas/`.
- [ ] **Step 6 (`3.6`) — Human-Authorized Release & Distribution Gate (`QA-GIT-GATE-01`):** Awaiting explicit operator authorization to push certified local commits, publish `v2.2.0` / `v2.0.0` tags to GitHub/PyPI/npmjs/Docker Hub/MCP Registry, upload `0.2.0-1` & `2.0.0-1` packages to Launchpad PPA, and process the `docs-11x` proposal.

---

## 🚧 Milestone 2: Wave 2 (`v1.1.0`) — Complete Lab Coverage & Release Parity

**Priority:** P1 | **Steps:** `5–8` (`1/4` completed) | **Depends On:** Wave 0–1 (graduated).  
**Verifiable Exit Criteria:** `6/6` operational products own an independent `QA-LAB-11X-STD` Ground-Truth Lab (`--network none`, `--json <= 2 KB`, `0` ANSI, Zero-Footprint); pre-release parity checks enforce `G1–G5`; offline Federation E2E certifies `mcp-proxmox-rest` → `HostGrid` → `ops-11x` SARIF 2.1.0 with zero live credentials.

- [x] **Step 5a (`2.0`) — Bootstrap `ops-11x-ecosystem` Global Control Plane (`v1.0.0`):** Established bilingual control-plane governance, cross-repo EARS spec index, Rule Zero offline unit/lab suite, and read-only GitHub Actions CI.
- [ ] **Step 5b (`2.1`) — `mcp-nginx-proxy-manager-lab` Ground-Truth Lab (`v1.0.0`):** Deliver `6+` offline adversarial scenarios (Virgin, Nominal, SSRF/DNS-pinning trap, Safe Mode rollback, RBAC/JWT scope enforcement, `SEC-17` prompt neutralization).
- [ ] **Step 6 (`2.2`) — Pre-Release Anti-Regression Guard:** Codify deterministic pre-release parity checks (`G1–G5`) across CI workflows and Launchpad `bzr/*` mirrors.
- [ ] **Step 7 (`2.3`) — Chained Offline Federation E2E (`mcp-proxmox-rest` → `HostGrid` → `ops-11x`):** Certify Proxmox Federation Bundle v1 ingestion into HostGrid and HostGrid SARIF 2.1.0 consumption by `ops-11x` with `0` cross-license code coupling.

---

## 🗑️ Legacy Deprecation Registry (`REQ-ECO-009`)

| Legacy Package / Mechanism | Status | Superseded By (Wave 3 Canonical) |
| :--- | :---: | :--- |
| **`precicd` (`inicio -i instalar`)** | **Deprecated** *(new Ops-11X deployments)* | Native DEB822 bootstrap → `myapt` + `midocker` + `ops-11x-target-host` / `ops-11x-runner-host` |
| **`cicd` (`deploy` / `rundeploy` / `expect`)** | **Deprecated** *(new Ops-11X deployments)* | `ops-11x` GitLab CI (`standalone`/`include`) & GitHub Actions CD → `ops-11x-deploy-gate` (SSH `ForceCommand`) |
| **Ansible / Semaphore (`blueprints/ansible-semaphore/`, `bpg/proxmox`)** | **Retired (`ops-11x v2.0.0`)** | `mcp-proxmox-rest v2.2.0` (Proxmox) + cloud-only AWS/Azure OpenTofu + `.deb` roles (`ops-11x-target-host`, `ops-11x-runner-host`) |
| **`software-properties-common` / `add-apt-repository`** | **Retired (Wave 3)** | Native APT DEB822 (`/etc/apt/sources.list.d/sinfallas-stuff.sources` + `/etc/apt/keyrings/sinfallas-stuff.asc`) + `myapt` |
