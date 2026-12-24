<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# EARS Specification: Simplified Hybrid Delivery Stack & End-to-End AI-Agent Deployment (`SPEC-OPS-ECOSYSTEM-WAVE3`)

- **Spec ID:** `SPEC-OPS-ECOSYSTEM-WAVE3`
- **Target Repository:** `tecno-consultores/ops-11x-ecosystem`
- **Status:** `APPROVED`
- **Origin:** `FORWARD` (Ratified `2026-12-24`)
- **Scope:** `ops-11x-ecosystem` governance docs (`README`, `ROADMAP`, `CONTRACTS`, `CHANGELOG`, `AGENTS.md`, `llms.txt`, `architecture/ops-11x-ecosystem.calm.json`), cross-repo coordination across `midocker` (`0.2.0-1`), `mcp-proxmox-rest` (`v2.2.0`) + `mcp-proxmox-lab` (`v1.1.0`), `ops-11x` (`v2.0.0`) + `ops-11x-lab` (`v1.1.0`) + Launchpad mirrors (`ops-11x-{target,runner}-host` `2.0.0-1`), `myapt` (`v0.1.0` Launchpad PPA parity), and consolidated EN/ES proposal drop to `docs-11x/propuestas/`

## 1. Strategic Architecture Summary (Wave 3)

| Lifecycle Stage | Canonical Tooling | Retired / Replaced |
| :--- | :--- | :--- |
| **1. Ticket Intake** | Operator summarizes ticket to AI agent → `client-topology.yaml` (`schema_version: "2.0"`) | External ticketing MCP bloat |
| **2. Repo Pre-Flight** | `mygit` + `qa-11x` + `ops-11x audit` (Rule Zero Docker) | Ad-hoc manual review |
| **3. Infrastructure Provisioning** | **On-Prem Proxmox:** `mcp-proxmox-rest` (`v2.2.0`, official Ubuntu 26.04 templates/images, `PVEAPIToken`, Safe Mode v2). **Cloud (AWS/Azure):** OpenTofu (official providers only) + DEB822 `cloud-init`. | `bpg/proxmox` (unofficial provider), custom Golden Templates |
| **4. Linux Host Configuration** | `myapt` (DEB822, zero `software-properties-common`) + `midocker` (`0.2.0-1`) + `ops-11x-target-host` / `ops-11x-runner-host` (`2.0.0-1` on `ppa:sinfallas/stuff`) | Ansible, Semaphore, `precicd` (`inicio -i instalar`), `cicd` (`deploy` / `rundeploy`), `software-properties-common` |
| **5. CI/CD & Immutable Deploy** | `ops-11x` GitLab CI (`standalone` + `include`) & **GitHub Actions** blueprints → `ops-11x-deploy-gate` (SSH `ForceCommand`). On-prem NAT: **1-LXC LAN Runner Hub** (outbound HTTPS `443`, zero inbound ports) or containerized single-host fallback. Agent forge ops via `gh` / `glab` (`QA-GIT-GATE-01`). | `gitlab-runner` `shell` executor + `sudo ALL` on prod hosts; `--registration-token` |
| **6. Edge Proxy, DNS & Network** | `mcp-nginx-proxy-manager`, `mcp-mikrotik-rest` (Safe Mode 60s), Cloudflare MCP (DNS) | Manual UI ClickOps |
| **7. Post-Deploy Verify & Day 2** | `ops-11x verify-deploy` / `verify_live_deployment` (JSON + ticket Markdown closure) + PBS coverage (`mcp-proxmox-rest`) + **`HostGrid`** (offline CVEs, drift, governed patching) | Unstructured manual checks, raw `docker.sock` agents |

## 2. Requirements (EARS)

- **REQ-ECO-007 (Ubiquitous):** `ROADMAP.{md,es.md}` SHALL define the acyclic dependency-ordered Wave 3 execution graph (`midocker` -> `mcp-proxmox-rest v2.2.0` + `mcp-proxmox-lab` -> `ops-11x v2.0.0` + `ops-11x-lab` + Launchpad mirrors -> `myapt v0.1.0` Launchpad PPA parity -> `ops-11x-ecosystem` & `docs-11x/propuestas/` proposal).
- **REQ-ECO-008 (Ubiquitous):** `CONTRACTS.{md,es.md}` SHALL record the updated zero-overlap ownership and license isolation matrix (`mcp-proxmox-rest` `MIT`, `ops-11x` `MIT`, `myapt` `MIT`, `midocker` `GPL-2.0-only`, `mygit` `GPL-2.0-only`, `HostGrid` `GPL-3.0-only`), preserving zero cross-license runtime imports (`REQ-ECO-005`).
- **REQ-ECO-009 (Ubiquitous):** `CONTRACTS.{md,es.md}` and `ROADMAP.{md,es.md}` SHALL explicitly mark `precicd` (`inicio -i instalar`) and `cicd` (`deploy`/`rundeploy`) as deprecated for new Ops-11X deployments, superseded by `myapt` + `midocker` + `ops-11x-target-host` + `ops-11x-runner-host`.
- **REQ-ECO-010 (Ubiquitous):** `AGENTS.md` and ecosystem documentation SHALL specify the required AI-agent deployment toolchain (`mygit`, `gh`, `glab`, cloud-only `tofu`, and active MCP servers `@sinfallas/mcp-qa-11x`, `@sinfallas/mcp-ops-11x`, `@sinfallas/mcp-proxmox-rest`, `@sinfallas/mcp-nginx-proxy-manager`, `@sinfallas/mcp-mikrotik-rest`, and Cloudflare MCP when applicable) enforcing `QA-GIT-GATE-01` and Safe Mode v2 human approval at infrastructure gates.
- **REQ-ECO-011 (Ubiquitous):** ALL updated guides, `README.{md,es.md}`, and the `docs-11x/propuestas/` proposal SHALL document native DEB822 `ppa:sinfallas/stuff` Day-0 bootstrap (`/etc/apt/sources.list.d/sinfallas-stuff.sources` + `/etc/apt/keyrings/sinfallas-stuff.asc` pinned to `6CBDF4AC1D98F36A67068B77AF4A89A7FBBEBFF2` -> `apt-get install -y myapt`) instead of `software-properties-common` or `add-apt-repository`.
- **REQ-ECO-012 (Ubiquitous):** `ops-11x-ecosystem` SHALL preserve `8/8` bilingual EN/ES document pairs (`REQ-ECO-001`), `## [Unreleased]` headings (`G1`), `AGENTS.md <= 8192 B`, `llms.txt <= 4096 B`, pass offline ephemeral non-root Docker QA (`make qa-all` / `certify_11x_gate`), and stop at certified local Git commits (`QA-GIT-GATE-01`).

## 3. Out of Scope (Anti-YAGNI)

- Modifying `qa-11x`, `HostGrid`, `mcp-mikrotik-rest`, `mcp-nginx-proxy-manager`, or `mygit` runtime code.
- Directly editing tracked files or running builds inside `tecno-consultores/docs-11x` (strictly single-writer inbox via `docs-11x/propuestas/`).
- Automated `git push` or package publishing to GitHub, npmjs, PyPI, Docker Hub, or Launchpad (`QA-GIT-GATE-01`).

## 4. Conformance Matrix

| Requirement | Enforced In | Verified By |
| :--- | :--- | :--- |
| `REQ-ECO-007` | `ROADMAP.{md,es.md}`, `CHANGELOG.{md,es.md}` | `tests/test_control_plane.unit.py::test_wave3_ecosystem_governance_contracts` |
| `REQ-ECO-008` | `CONTRACTS.{md,es.md}`, `architecture/ops-11x-ecosystem.calm.json` | `tests/test_control_plane.unit.py::test_wave3_ecosystem_governance_contracts` |
| `REQ-ECO-009` | `CONTRACTS.{md,es.md}`, `ROADMAP.{md,es.md}` | `tests/test_control_plane.unit.py::test_wave3_ecosystem_governance_contracts` |
| `REQ-ECO-010` | `AGENTS.md`, `llms.txt` | `tests/test_control_plane.unit.py::test_wave3_ecosystem_governance_contracts` |
| `REQ-ECO-011` | `README.{md,es.md}`, `CONTRACTS.{md,es.md}`, `docs-11x/propuestas/2026-12-24-ops-11x-wave3-simplified-stack.md` | `tests/test_control_plane.unit.py::test_wave3_ecosystem_governance_contracts` |
| `REQ-ECO-012` | `*.md`, `*.es.md`, `AGENTS.md`, `llms.txt`, `tests/lab/run-lab.py` | `tests/test_control_plane.unit.py`, `tests/lab/run-lab.py` |
