<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🔐 Shared Contracts & License Isolation Registry (`CONTRACTS.md`) — `ops-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](CONTRACTS.es.md)

**Scope:** Single source of truth tracking all cross-repo artifact contracts, zero-overlap ownership boundaries, legacy deprecations, publication channels, license isolation (`MIT` vs `GPL-3.0-only` vs `GPL-2.0-only`), and permanent regression guards across the Ops-11X Sovereign Infrastructure & Tooling Family.  
**Execution Queue:** [ROADMAP.md](ROADMAP.md)

---

## 📋 Master Shared Contracts Matrix

Status legend: `🟡 Planned` · `✅ Frozen` (schema/contract verified offline across producer & consumer).

| Contract / Artifact | Producer | Consumer(s) | Version | Key Invariants & Guards | Status |
| :--- | :--- | :--- | :---: | :--- | :---: |
| `QA-11X ↔ Ops-11X` Freeze Ledgers (`contracts/v1.{0,1}.0-freeze.json`, `contracts/v2.0.0-freeze.json`) | `qa-11x`, `ops-11x` (`v2.0.0` → `v2.1.2`) | `ops-11x` (`deploy_gate`, `verify_deploy`, MCP `9` tools) | `"1.0.0"` / `"1.1.0"` / `"2.0.0"` | Preserves `v1.0.0` & `v1.1.0` untouched; freezes `v2.0.0` 9-tool MCP ceiling (`verify_live_deployment`), `schema_version: "2.0"` (`ghcr`, `ssh_forced_command`), cloud-only OpenTofu, fail-closed `.cosign.bundle` & `--dr-receipt` | ✅ Frozen (`ops-11x v2.1.2`) |
| **Curated Proxmox Guest Provisioning, PDM 1.0 GA & Guest Blueprints Contract** (`proxmox_provision_guest`, PDM RO Federation, `proxmox_export_guest_blueprint` / `proxmox_guest_manifest v1.0`, ADR-0009 + ADR-0010) | `mcp-proxmox-rest` (`v2.2.0` → `v3.2.0`) | AI agents, `ops-11x` (`provisioner: "mcp-proxmox-rest"`), `HostGrid` | `"3.2.0"` | `30` MCP tools (`24` non-mutation RO/plan/export/docs + `6` opt-in mutations; zero guest `DELETE` endpoints), 100% `PVEAPIToken`/`PBSAPIToken`/`PDMAPIToken`, PDM 1.0 GA read-only federation (`REQ-124..REQ-126`), canonical `proxmox_guest_manifest` `v1.0` (`0600` + `.sha256` `O_EXCL` confined in `PROXMOX_MANIFEST_DIR`, dual RBAC `proxmox:read` + `proxmox:audit`/`proxmox:mutate` for `write_file: true`, PBS-agnostic `decommission_gate` supporting `pbs_verified`/`pve_vzdump`/`allow_stateless` & blocking `protection=1`/protected tags/`TEMPLATE_GUEST`, optional RFC 5737/3849 `sanitize_network`, `proxmox_provision_guest` `export_manifest`, `proxmox_diff_config` guest-level drift, `REQ-127..REQ-135`), official Ubuntu 26.04 templates/images, Safe Mode v2 + `PlanStore` (`REQ-109` strict `uid === owner`), Docker-LXC stopped handoff (`start: 0` + `manual_next_step`), `pbs_backup_coverage`, non-destructive `UPID_TIMEOUT` | ✅ Frozen (`v3.2.0`) |
| **Proxmox → HostGrid Federation Bundle v1** (`<target>.federation.json` + `.sha256`) | `mcp-proxmox-rest` | `HostGrid` | `"1.0"` | Local `0600` file exchange correlating PVE hypervisor FQDNs with HostGrid Linux patching inventories; `0` runtime code coupling (`MIT` → `GPL-3.0-only`); certified offline via `tests/test_federation_e2e.unit.py` | ✅ Frozen (`v3.2.0`) |
| **HostGrid → Hub / Ops SARIF 2.1.0** (`export_host_report` / `GET /api/v1/reports/hosts/{id}?format=sarif`) | `HostGrid` | `ops-11x`, `qa-11x-hub` | `"2.1.0"` | `SEC-06` redacted SARIF (`0` cleartext secrets/snippets), `0` shared credentials, `0` runtime code coupling (`GPL-3.0-only` → `MIT`); certified offline via `tests/test_federation_e2e.unit.py` | ✅ Frozen (`v0.3.3`) |
| **Official MCP Registry Manifests** (`server.json` + `.claude-plugin/` + `gemini-extension.json` + `*.calm.json`) | `ops-11x`, `mcp-proxmox-rest`, `mcp-mikrotik-rest`, `mcp-nginx-proxy-manager`, `mcp-dockerhub-rest` | Official MCP Registry, `npmjs`, IDE clients | SemVer parity | Exact version parity across all manifests, `server.json` `description <= 100` chars, `npmjs`-only package declaration for standalone MCPs | ✅ Frozen |
| **Ground-Truth Laboratories (`QA-LAB-11X-STD`)** (`run-lab.sh --json all`) | `ops-11x-lab` (`8/8`), `myapt-lab` (`35/35`), `mcp-proxmox-lab` (`9/9`), `hostgrid-lab` (`7/7`), `mcp-mikrotik-lab` (`7/7`), `mcp-nginx-proxy-manager-lab` (`6/6`), `mcp-dockerhub-lab` (`7/7`), `mygit-lab` (`6/6`) | All sibling repos, `docs-11x` | `"2.2.0"` | `85/85` scenarios PASS offline across `8/8` labs, `--network none --read-only --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`, `:ro` upstream mount, `--json <= 2 KB`, `0` ANSI, Zero-Footprint SHA-256 | ✅ Frozen (`v2.2.0`) |
| **Launchpad Manual `.deb` Payloads & Native DEB822 Bootstrap** (`ppa:sinfallas/stuff`) | `ops-11x` (`2.1.2-1`), `midocker` (`0.2.2-1`), `myapt` (`0.2.2-1`), `HostGrid` (`0.3.3-1`), `mygit` (`2.6.1-1`) | Ubuntu `24.04` (`noble`) & `26.04` (`resolute`) hosts | DEB822 | Native `/etc/apt/sources.list.d/sinfallas-stuff.sources` + `/etc/apt/keyrings/sinfallas-stuff.asc` (`6CBDF4AC1D98F36A67068B77AF4A89A7FBBEBFF2`); zero `software-properties-common` / `add-apt-repository`; zero `.deb` GitHub Actions APT publishing | ✅ Frozen |
| **Pre-Release Anti-Regression Guard & Federation Verifier** (`scripts/pre_release_guard.py`) | `ops-11x-ecosystem` (`v2.0.0`) | All `17` Ops-11X repositories & `bzr/*` mirrors | `"2.0.0"` | Deterministic offline enforcement of `G1–G5` + `LIC-ISO` license isolation and chained Proxmox → HostGrid → Ops-11X SARIF federation checks | ✅ Frozen (`v2.0.0`) |
| **Unified Technical Docs Single-Writer Inbox** (`docs-11x/propuestas/*.md`) | All Ops-11X repos | `tecno-consultores/docs-11x` | `SEC-06` | Sibling agents never edit tracked files in `docs-11x`; verified EN/ES updates drop into `docs-11x/propuestas/YYYY-MM-DD-<project>-<slug>.md` | ✅ Frozen |

---

## ⚖️ Zero-Overlap Ownership & License Isolation Matrix (`REQ-ECO-005` / `REQ-ECO-008`)

| Ownership Domain | Canonical Owner | License | Integration Boundary (`0` Cross-License Runtime Imports) |
| :--- | :--- | :---: | :--- |
| **On-Prem Proxmox Provisioning, PDM 1.0 GA, Guest Blueprints & PBS Coverage** | `mcp-proxmox-rest` (`v3.2.0`, `30` tools) | `MIT` | REST API (`PVEAPIToken`/`PBSAPIToken`/`PDMAPIToken`), Safe Mode v2 `PlanStore` (`REQ-109`), `proxmox_guest_manifest v1.0` (`PROXMOX_MANIFEST_DIR`, ADR-0010, zero guest `DELETE`), Federation Bundle v1 JSON |
| **Cloud IaC (AWS/Azure OpenTofu), CI/CD Blueprints, Deploy Gate & `verify-deploy`** | `ops-11x` (`v2.1.2`, `9` MCP tools) + `ops-11x-{target,runner}-host` (`2.1.2-1`) | `MIT` | Frozen JSON/SARIF contracts, SSH `ForceCommand`, GitHub Actions & GitLab CI YAML |
| **Day-0/1 Native DEB822 APT Provisioning** | `myapt` (`v0.2.2`, Launchpad PPA `ppa:sinfallas/stuff`) & `myapt-lab` | `MIT` | External CLI binary (`0` runtime code coupling into copyleft packages) |
| **Docker Engine & AI Tooling Metapackage** | `midocker` (`0.2.2-1`, Launchpad PPA `ppa:sinfallas/stuff`) | `GPL-2.0-only` | Standalone `.deb` package (`Depends:` includes `docker-model-plugin`, `cagent`, `docker-sbx`); `0` imports into MIT repos |
| **AI-Safe GitOps CLI** | `mygit` (`v2.6.1`) & `mygit-lab` (`v1.1.0`, `sinfallas/*`) | `GPL-2.0-only` | Invoked strictly as an external CLI binary (`mygit --json`, `QA-GIT-GATE-01`); `0` code imports |
| **Day-2 Linux Patching, Offline CVEs & Drift** | `HostGrid` (`v0.3.3`) & `hostgrid-lab` (`v1.1.0`) | `GPL-3.0-only` | Communicates with `MIT` repos strictly via Federation Bundle JSON, SARIF 2.1.0, and HTTP/CLI contracts (`0` shared libraries) |
| **Network, Edge Proxy & Registry MCPs + Control Plane / Portal** | `mcp-mikrotik-rest` (`v3.1.1`, `30` tools), `mcp-nginx-proxy-manager` (`v1.3.0`, `40` tools), `mcp-dockerhub-rest` (`v1.3.0`, `37` tools), `ops-11x-ecosystem` (`v2.2.0`), `ops-11x-website` | `MIT` | Standalone `npmjs`-only MCPs & static/governance repositories |

---

## 🗑️ Legacy Deprecation Registry (`REQ-ECO-009`)

| Deprecated Artifact | Status | Canonical Replacement |
| :--- | :---: | :--- |
| **`precicd` (`inicio -i instalar`)** | Deprecated for new Ops-11X deployments | Native DEB822 `ppa:sinfallas/stuff` + `myapt` + `midocker` + `ops-11x-target-host` / `ops-11x-runner-host` |
| **`cicd` (`deploy` / `rundeploy` / `expect`)** | Deprecated for new Ops-11X deployments | `ops-11x` GitLab CI (`standalone` / `include`) + GitHub Actions CD + `ops-11x-deploy-gate` |
| **Ansible / Semaphore & `bpg/proxmox`** | Retired (`ops-11x v2.0.0`, ADR-0002) | `mcp-proxmox-rest v2.2.0` + cloud-only AWS/Azure OpenTofu + `.deb` role packages |

---

## 📦 Authoritative Distribution Channels Matrix

| Repository / Package | PyPI | npmjs + MCP Registry | Docker Hub | GitHub Releases | Launchpad PPA (`ppa:sinfallas/stuff`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`ops-11x`** | `ops-11x` (`2.1.2`) | `@sinfallas/mcp-ops-11x` (`2.1.2`) | `sinfallas/base-ops-11x:2.1.1` (`amd64`/`arm64`) | `v2.1.2` | `ops-11x-{target,runner}-host` (`2.1.2-1`) |
| **`myapt`** | — | — | — | `v0.2.2` | `myapt` (`0.2.2-1`, `noble`/`resolute`) |
| **`midocker`** | — | — | — | — | `midocker` (`0.2.2-1`, `noble`/`resolute`) |
| **`HostGrid`** | — | — *(embedded `hostgrid-mcp`)* | `sinfallas/hostgrid-{server,web,relay}:0.3.3` (`amd64`/`arm64`) | `v0.3.3` (static binaries, SBOM) | `hostgrid-{agent,relay}` (`0.3.3-1`, `noble`/`resolute`) |
| **`mcp-proxmox-rest`** | — | `@sinfallas/mcp-proxmox-rest` (`3.2.0`) | — *(`npmjs`-only)* | `v3.2.0` | — |
| **`mcp-mikrotik-rest`** | — | `@sinfallas/mcp-mikrotik-rest` (`3.1.1`) | — *(`npmjs`-only)* | `v3.1.1` | — |
| **`mcp-nginx-proxy-manager`** | — | `@sinfallas/mcp-nginx-proxy-manager` (`1.3.0`) | — *(`npmjs`-only)* | `v1.3.0` | — |
| **`mcp-dockerhub-rest`** | — | `@sinfallas/mcp-dockerhub-rest` (`1.3.0`) | — *(`npmjs`-only)* | `v1.3.0` | — |
| **`mygit`** | `mygit-cli` (`2.6.1`) | — | — | `v2.6.1` | `mygit` (`2.6.1-1`, `noble`/`resolute`) |

---

## 🛡️ Permanent CI & Release Anti-Regression Guards (`G1–G5`)

| Guard | Incident Prevented | Mandatory Invariant |
| :---: | :--- | :--- |
| **`G1`** | `ops-11x` `certify_11x_gate` failure after release cut | Always preserve `## [Unreleased]` above newly cut `## [X.Y.Z]` entries in `CHANGELOG.{md,es.md}`. |
| **`G2`** | `mcp-mikrotik-rest` `qa-e2e` & `qa-pack` CI failure after `base-node-ionic:26` rotation | Pin `playwright-core` + `@axe-core/playwright` in `devDependencies` (`pnpm-lock.yaml`) matching `mcr.microsoft.com/playwright` digest, and use `pnpm pack` under `npm-shield.sh`. |
| **`G3`** | `HostGrid` `test-e2e-stack` & `HostGrid Release` failure on `v0.3.1` | Explicitly bind-mount `-v "$TMP_DIR:$TMP_DIR"` whenever ephemeral E2E helpers write outside `$ROOT_DIR`, and wire all fail-closed production env vars (`HOSTGRID_AUDIT_HMAC_KEY`) into `docker-compose.integration.yml` and `validate-compose`. |
| **`G4`** | `mygit` clean-checkout `verificar-secretos.sh` & `qa-integration` failures | Construct synthetic secret test fixtures dynamically (or annotate `# qa-secret-fixture-ok`) and pass `--no-cov` on single-test integration targets when global `--cov-fail-under=95` is enforced in `qa-unit`. |
| **`G5`** | Launchpad PPA drift & Ubuntu `24.04`/`26.04` packaging regressions | Sync Launchpad Git mirrors (`bzr/*`) on every runtime/payload release (`midocker`, `myapt`, `mygit`, `ops-11x-{target,runner}-host`), verify offline with `dpkg-buildpackage` + `lintian`, and preserve Ubuntu `24.04`/`26.04` compatibility. |
