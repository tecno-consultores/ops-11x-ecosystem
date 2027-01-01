<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 📜 Global Ecosystem Changelog (`CHANGELOG.md`) — `ops-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](CHANGELOG.es.md)

All notable suite-level wave closures, cross-repo contract freezes, and governance milestones across the **Ops-11X Sovereign Infrastructure & Tooling Family** are documented here following [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [2.2.0] - 2027-01-01

### Added
- **Proxmox On-Demand Guest Blueprints, Provisioning Manifests & Pre-Delete Tombstones (`mcp-proxmox-rest v3.2.0` + `mcp-proxmox-lab v1.5.0`):**
  - Synchronized control-plane manifests (`README.{md,es.md}`, `CONTRACTS.{md,es.md}`, `ROADMAP.{md,es.md}`, `llms.txt`, and `architecture/ops-11x-ecosystem.calm.json`) with **`@sinfallas/mcp-proxmox-rest v3.2.0`** (`MIT`, tag `v3.2.0` @ `714af2e`, `main` @ `a7b0a43`, `ADR-0010`, `SPEC-V320-GUEST-BLUEPRINTS-AND-PREDELETE-TOMBSTONES`, `REQ-127..REQ-135`, built atop `v3.1.0` PDM 1.0 GA) published live on GitHub Releases, npmjs (`@sinfallas/mcp-proxmox-rest@3.2.0`), and Official MCP Registry (`io.github.tecno-consultores/mcp-proxmox-rest@3.2.0`):
    - Expanded MCP catalog from `29` → **`30` tools** (`24` non-mutation RO/plan/export/docs + `6` opt-in Safe Mode v2 mutations; preserving zero guest `DELETE` endpoints per ADR-0009 + ADR-0010).
    - Froze tool #30 **`proxmox_export_guest_blueprint`** (profiles `full` `30`, `sre-ro` `16`, `secops-audit` `13`, `vmware-migration` `14`; PVE-only; dual RBAC `proxmox:read` in-memory and `proxmox:audit`/`proxmox:mutate` for `write_file: true`) emitting canonical `proxmox_guest_manifest` `v1.0` (`0600` + `.sha256` `O_EXCL` confined in `PROXMOX_MANIFEST_DIR`) with PVE + native `vzdump` + PBS graph, PBS-agnostic `decommission_gate` (`pbs_verified`, `pve_vzdump`, `allow_stateless`; blocking `protection=1`, protected tags, and `template=1` `TEMPLATE_GUEST`), `SEC-06` redaction, and optional RFC 5737/3849 `sanitize_network: true`.
    - Recorded opt-in `export_manifest`/`manifest_subdir`/`filename`/`workload_metadata` on **`proxmox_provision_guest`** (`REQ-133`, `dry_run` + `live`) and guest-level `drift_baseline` support on **`proxmox_diff_config`** (`REQ-134`, `PROXMOX_BASELINE_DIR`/`PROXMOX_MANIFEST_DIR`, fail-closed refusal of `sanitized_network: true`).
    - Verified QA-11X Enterprise certification: `50/50` suites (`256/256` tests, `99.09%` lines / `97.38%` branches / `99.60%` functions, `59/59 >= 95%`), `33/33` Stryker modules `>= 80%` MSI (`mcp-runtime` `87.36%`: `guestBlueprint.ts` `89.55%`, `guestBlueprintSanitizer.ts` `90.86%`), `30/30` TLS 1.3 Compose E2E + `20` BDD, `8/8` BATS, `0` DAST, `3/11` Promptfoo, `5/5` Chaos, `0` Trivy HIGH/CRITICAL, Graphify `3,211` nodes / `9,100` edges, CALM `13/12/3`, and `certify_11x_gate` PASS.
  - Synchronized **`mcp-proxmox-lab v1.5.0`** (`MIT`, tag & `main` @ `7e53f79`, GitHub Release `v1.5.0`) adding the 9th offline Ground-Truth scenario **`09-guest-blueprints-and-predelete`** (preserving `08-pdm-1-ga-federation`): `9/9` offline scenarios PASS + `3/3` `lab-selftest` + `4/4` `live-e2e-selftest` + CALM `4/3/3` + `certify_11x_gate` PASS, raising the family Ground-Truth Labs baseline from `84/84` → **`85/85` offline scenarios PASS** (`8/8` labs).

## [2.1.1] - 2027-01-01

### Changed
- **Control-Plane Parity & QA-11X v3.32 Alignment (`v2.1.1`):**
  - Synchronized ecosystem control-plane manifests (`README.{md,es.md}`, `CONTRACTS.{md,es.md}`, `ROADMAP.{md,es.md}`, `llms.txt`, and `architecture/ops-11x-ecosystem.calm.json`) with all live published versions across GitHub Releases, npmjs, Official MCP Registry, PyPI, Docker Hub, and Launchpad PPA (`ppa:sinfallas/stuff`):
    - **`mcp-mikrotik-rest v3.1.1`** (RouterOS v7.13–7.25+ curated singletons, strict-boolean `on-link` allowlist, headless elicitation & `doctor` `approval_mode` diagnostics, `REQ-321..REQ-323`) + **`mcp-mikrotik-lab v1.2.1`** (`12/12` BATS, `9/9` Node, `7/7` offline Ground-Truth PASS).
    - **`mygit v2.6.1`** (`PyPI mygit-cli 2.6.1`, Launchpad `mygit 2.6.1-1`, newly published GitHub Releases `v2.6.0` & `v2.6.1`, `mygit-lab v1.1.0` `6/6` PASS).
    - **`midocker 0.2.2-1`** on Launchpad PPA (`daemon.json` log rotation `0.2.1-1` + `/home/*` human UID `>= 1000` docker group provisioning `0.2.2-1`).
    - **`ops-11x v2.1.2`** multi-arch Docker Hub image **`sinfallas/base-ops-11x:2.1.1`** and **`HostGrid v0.3.3`** Launchpad PPA packages **`hostgrid-{agent,relay} 0.3.3-1`**.
  - Upgraded `architecture/ops-11x-ecosystem.calm.json` metadata to `QA-11X v3.32` (`v2.1.1`) and refreshed Single-Writer proposals in `docs-11x/propuestas/` and `ops-11x-website/propuestas/`.

## [2.1.0] - 2027-01-01

### Added
- **Wave 4.1 — Proxmox Datacenter Manager (PDM) 1.0 GA Read-Only Federation (`mcp-proxmox-rest v3.1.0` + `mcp-proxmox-lab v1.4.0`):**
  - Promoted PDM from experimental preview to GA (`SPEC-V310-PDM-GA-FEDERATION`, `REQ-124..REQ-126`): dedicated `pdmCollector.ts`, native `PDMAPIToken` auth over TLS 1.3 (`8443`), `/api2/json/{remotes,resources,ceph,sdn}` correlation, worst-case Ceph aggregation, HTTP `403` RBAC Auditor guidance, and fail-closed `allow_writes: true` rejection — published live on npmjs + Official MCP Registry (`244/244` tests, `99.00%` lines, `80.68%` Stryker MSI on `pdmCollector.ts`).
  - Expanded `mcp-proxmox-lab` to `v1.4.0` with Scenario `08-pdm-1-ga-federation` (`8/8` offline scenarios PASS + `3/3` `lab-selftest` + `4/4` `live-e2e-selftest`).
- **Wave 4.2 — OCI v1.1 SBOM/Attestation Diffing & Strictly Opt-In Multi-Registry (`mcp-dockerhub-rest v1.3.0` + `mcp-dockerhub-lab v1.2.0`):**
  - Delivered `SPEC-V130-SBOM-DIFF-AND-OCI-OPTIN` (`REQ-031..REQ-033`): read-only `sre-ro` tool #37 `hub_diff_sbom_attestations` (`20/29/36/37` across profiles, CLI `tag sbom-diff`, CycloneDX/SPDX/DSSE diff `<= 2 MiB`, OCI 1.1 Referrers + inline + `sha256-<hex>` tag fallback) and opt-in `DOCKERHUB_OCI_EXTRA_REGISTRIES` (`GHCR`, `Zot`, `Harbor`, default empty) with SSRF-safe `WWW-Authenticate: Bearer` realm validation — published live on npmjs + Official MCP Registry (`87/87` tests, `99.71%` lines, `84.44%` Stryker MSI across `29` modules).
  - Expanded `mcp-dockerhub-lab` to `v1.2.0` with Scenario `07-sbom-diff-and-optin-oci-v11` (`7/7` offline scenarios PASS, `23/23` BATS, `4/4` Node harness tests).
- **Ecosystem Parity & Lab Sync:** Published `@sinfallas/mcp-nginx-proxy-manager@1.3.0` live on npmjs + Official MCP Registry, released `ops-11x-lab v1.2.1` (`8/8` BATS, `8/8` Ground-Truth PASS), raising the ecosystem laboratory baseline to **`8/8` Ground-Truth Labs (`84/84` offline scenarios PASS)**, updated FINOS CALM (`8/8/5`) and `llms.txt`, and dropped Wave 4 Single-Writer proposals into `docs-11x/propuestas/` and `ops-11x-website/propuestas/`.

## [2.0.0] - 2026-12-31

### Added
- **Wave 2 & Wave 3 Graduation (`v2.0.0` Ecosystem Release):**
  - Published **Wave 2 Step `2.1`** — new standalone `QA-LAB-11X-STD` Ground-Truth Laboratory [`tecno-consultores/mcp-nginx-proxy-manager-lab`](https://github.com/tecno-consultores/mcp-nginx-proxy-manager-lab) (`v1.0.0`, `6/6` offline adversarial scenarios), expanding the ecosystem to **`8/8` Ground-Truth Labs (`82/82` offline scenarios PASS)**.
  - Codified **Wave 2 Step `2.2`** — deterministic Pre-Release Anti-Regression Guard (`scripts/pre_release_guard.py`) enforcing `G1–G5` (`## [Unreleased]`, `pnpm` lock/digest parity, container mount/env wiring, synthetic secret fixture discipline, Launchpad PPA sync) plus `LIC-ISO` cross-license boundary verification.
  - Certified **Wave 2 Step `2.3`** — Chained Offline Federation E2E suite (`tests/test_federation_e2e.unit.py`) proving `mcp-proxmox-rest` Federation Bundle v1 (`.federation.json` + `.sha256`) → `HostGrid` SARIF 2.1.0 (`SEC-06` redacted) → `ops-11x` consumption with `0` live credentials and `0` cross-license runtime code imports.
  - Completed **Wave 3 Step `3.6`** and all ecosystem minor/patch releases: `ops-11x v2.1.2` (PyPI, npmjs, MCP Registry, Launchpad `ops-11x-{target,runner}-host 2.1.2-1`), `myapt v0.2.2` + `myapt-lab v0.2.2` (`35/35` PASS, Launchpad `0.2.2-1`), `HostGrid v0.3.3` + `hostgrid-lab v1.1.0` (`7/7` PASS), `mcp-proxmox-rest v3.0.2` (`REQ-109` strict `uid === owner`, npmjs + MCP Registry), `mcp-mikrotik-rest v3.1.0` (`30` tools incl. `mikrotik_plan_maintenance_waves`, `doh`/`vrf`/`ipv6_nd`, IPv6 CIS parity, client mTLS, OIDC JWKS, npmjs + MCP Registry) + `mcp-mikrotik-lab v1.2.0` (`7/7` PASS), `mcp-nginx-proxy-manager v1.3.0` (`40` tools incl. `npm_batch_fleet_audit`, SSRF-pinned OIDC JWKS), `mcp-dockerhub-rest v1.2.1` + `mcp-dockerhub-lab v1.1.0` (`6/6` PASS, npmjs + MCP Registry), `mygit v2.5.3` + `mygit-lab v1.1.0` (`6/6` PASS), and `ops-11x-lab v1.2.0` (`8/8` PASS).
  - Upgraded `architecture/ops-11x-ecosystem.calm.json` to `QA-11X v3.30`, rotated `docker-compose.qa.yml` pinned Python digest, graduated Wave 2 & Wave 3 out of living `ROADMAP.{md,es.md}`, and dropped bilingual Single-Writer proposals into `docs-11x/propuestas/` and `ops-11x-website/propuestas/`.

## [1.1.0] - 2026-12-24

### Added
- **Wave 3 — Simplified Hybrid Delivery Stack & End-to-End AI-Agent Deployment (`SPEC-OPS-ECOSYSTEM-WAVE3`, `REQ-ECO-007..012`):**
  - Promoted `docs/specs/ecosystem/wave3-simplified-hybrid-delivery-and-agent-ops.spec.md` and codified the acyclic Wave 3 execution graph across `midocker` (`0.2.0-1`), `mcp-proxmox-rest` (`v2.2.0`, `29` tools, ADR-0009) + `mcp-proxmox-lab` (`v1.1.0`, `7/7` PASS), `ops-11x` (`v2.0.0`, `9` MCP tools, `verify-deploy`, GitHub Actions CD, standalone GitLab CI, cloud-only OpenTofu, `contracts/v2.0.0-freeze.json`, ADR-0002) + `ops-11x-lab` (`v1.1.0`, `7/7` PASS) + Launchpad mirrors `ops-11x-{target,runner}-host` (`2.0.0-1`), and `myapt` (`v0.1.0`, Launchpad PPA `ppa:sinfallas/stuff` parity).
  - Documented zero-overlap ownership & MIT/GPL-2.0/GPL-3.0 isolation matrix (`REQ-ECO-008`), explicit deprecation registry for `precicd` (`inicio -i instalar`) and `cicd` (`deploy`/`rundeploy`) (`REQ-ECO-009`), AI-agent deployment toolchain checklist (`mygit`, `gh`, `glab`, `tofu`, active MCPs, `QA-GIT-GATE-01`, Safe Mode v2) (`REQ-ECO-010`), and native APT DEB822 Day-0 bootstrap replacing `software-properties-common` (`REQ-ECO-011`).
  - Dropped consolidated EN/ES `SEC-06` documentation proposal into `docs-11x/propuestas/2026-12-24-ops-11x-wave3-simplified-stack.md` while stopping strictly at certified local Git commits (`QA-GIT-GATE-01`).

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
