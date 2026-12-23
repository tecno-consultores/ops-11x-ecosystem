<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🔐 Shared Contracts & License Isolation Registry (`CONTRACTS.md`) — `ops-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](CONTRACTS.es.md)

**Scope:** Single source of truth tracking all cross-repo artifact contracts, publication channels, license isolation boundaries (`MIT` vs `GPL-3.0-only` vs `GPL-2.0-only`), and permanent regression guards across the `13`-repository Ops-11X Sovereign Infrastructure & Tooling Family.  
**Execution Queue:** [ROADMAP.md](ROADMAP.md)

---

## 📋 Master Shared Contracts Matrix

Status legend: `🟡 Planned` · `✅ Frozen` (schema/contract verified offline across producer & consumer).

| Contract / Artifact | Producer | Consumer(s) | Version | Key Invariants & Guards | Status |
| :--- | :--- | :--- | :---: | :--- | :---: |
| `QA-11X ↔ Ops-11X` Freeze Ledgers (`contracts/v1.{0,1}.0-freeze.json`) | `qa-11x` (`qa-testing-blueprints`), `qa-11x-fleet-sync` | `ops-11x` (`engine/deploy_gate.py`, `ops-11x-qa-gate.yml`) | `"1.0.0"` / `"1.1.0"` | Frozen `"APTO PARA MERGE"\|"BLOQUEADO"`, canonical `attestation_sha256`, `worktree_clean: true`, fail-closed `.cosign.bundle` & `OPS11X_REQUIRE_HMAC=true`, mandatory `--dr-receipt` | ✅ Frozen (`ops-11x v1.1.2`) |
| **Proxmox → HostGrid Federation Bundle v1** (`<target>.federation.json` + `.sha256`) | `mcp-proxmox-rest` | `HostGrid` | `"1.0"` | Local `0600` file exchange correlating PVE hypervisor FQDNs with HostGrid Linux patching inventories; `0` runtime code coupling (`MIT` → `GPL-3.0-only`) | ✅ Frozen (`v1.2.1`) |
| **HostGrid → Hub / Ops SARIF 2.1.0** (`export_host_report` / `GET /api/v1/reports/hosts/{id}?format=sarif`) | `HostGrid` | `ops-11x`, `qa-11x-hub` | `"2.1.0"` | `SEC-06` redacted SARIF (`0` cleartext secrets/snippets), `0` shared credentials, `0` runtime code coupling (`GPL-3.0-only` → `MIT`) | ✅ Frozen (`v0.3.2`) |
| **Official MCP Registry Manifests** (`server.json` + `.claude-plugin/` + `gemini-extension.json` + `*.calm.json`) | `ops-11x`, `mcp-proxmox-rest`, `mcp-mikrotik-rest`, `mcp-nginx-proxy-manager` | Official MCP Registry, `npmjs`, IDE clients | SemVer parity | Exact version parity across all `6` manifests, `server.json` `description <= 100` chars, `npmjs`-only package declaration for standalone MCPs | ✅ Frozen |
| **Ground-Truth Laboratories (`QA-LAB-11X-STD`)** (`run-lab.sh --json all`) | `ops-11x-lab`, `hostgrid-lab`, `mcp-proxmox-lab`, `mcp-mikrotik-lab`, `mygit-lab` | All sibling repos, `docs-11x` | `"1.0.0"` | `32/32` scenarios PASS, `--network none --read-only --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`, `:ro` upstream mount, `--json <= 2 KB`, `0` ANSI, Zero-Footprint SHA-256 | ✅ Frozen (`v1.0.0`) |
| **Launchpad Manual `.deb` Payloads & Mirrors** (`MANIFEST.json` / `bzr/*`) | `ops-11x` (`packaging/deb-payloads/`), `mygit` (`debian/`) | Launchpad PPA `ppa:sinfallas/stuff` (`noble`, `resolute`) | `1.1.0-1` / `2.5.2-1` | Verified clean payloads + `MANIFEST.json`; zero `.deb` GitHub Actions publishing to APT; Ubuntu 24.04 `setuptools>=61.0` compatibility preserved in Launchpad `mygit` mirror | ✅ Frozen |
| **Unified Technical Docs Single-Writer Inbox** (`docs-11x/propuestas/*.md`) | All `13` Ops-11X repos | `tecno-consultores/docs-11x` | `SEC-06` | Sibling agents never edit tracked files in `docs-11x`; verified EN/ES updates drop into `docs-11x/propuestas/YYYY-MM-DD-<project>-<slug>.md` | ✅ Frozen |

---

## ⚖️ License Isolation Boundaries (`MIT` ↔ `GPL-3.0-only` ↔ `GPL-2.0-only`)

| License Zone | Repositories | Coupling Policy |
| :--- | :--- | :--- |
| **`MIT`** | `ops-11x-ecosystem`, `ops-11x`, `ops-11x-lab`, `mcp-proxmox-rest`, `mcp-proxmox-lab`, `mcp-mikrotik-rest`, `mcp-mikrotik-lab`, `mcp-nginx-proxy-manager`, `ops-11x-website` | Core engine, MCP adapters, and web portal remain permissively licensed (`MIT`). |
| **`GPL-3.0-only`** | `HostGrid`, `hostgrid-lab` | Day-2 fleet control plane and lab; communicates with `MIT` repos strictly via decoupled JSON/SARIF/HTTP/CLI artifact contracts (`0` shared libraries or vendored imports). |
| **`GPL-2.0-only`** | `mygit`, `mygit-lab` (`sinfallas/*`) | Independent personal GitOps/tooling peer governed under the same QA-11X enterprise discipline; invoked strictly as an external CLI binary (`0` code imports). |

---

## 📦 Authoritative Distribution Channels Matrix

| Repository | PyPI | npmjs + MCP Registry | Docker Hub | GitHub Releases | Launchpad PPA (`ppa:sinfallas/stuff`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`ops-11x`** | `ops-11x` (`1.1.2`) | `@sinfallas/mcp-ops-11x` (`1.1.2`) | `sinfallas/base-ops-11x:1.1.2` | `v1.1.2` | `ops-11x-{target,runner}-host` (`1.1.0-1`) |
| **`HostGrid`** | — | — *(embedded `hostgrid-mcp`)* | `sinfallas/hostgrid-{server,web,relay}:0.3.2` (`amd64`/`arm64`) | `v0.3.2` (`17` assets: binaries, `.deb`/`.rpm`, SBOM) | — |
| **`mcp-proxmox-rest`** | — | `@sinfallas/mcp-proxmox-rest` (`1.2.1`) | — *(`npmjs`-only)* | `v1.2.1` | — |
| **`mcp-mikrotik-rest`** | — | `@sinfallas/mcp-mikrotik-rest` (`2.0.1`) | — *(`npmjs`-only)* | `v2.0.1` | — |
| **`mcp-nginx-proxy-manager`** | — | `@sinfallas/mcp-nginx-proxy-manager` (`1.0.0`) | — *(`npmjs`-only)* | `v1.0.0` | — |
| **`mygit`** | `mygit-cli` (`2.5.2`) | — | — | `v2.5.2` | `mygit` (`2.5.2-1`, `noble`/`resolute`) |

---

## 🛡️ Permanent CI & Release Anti-Regression Guards (`G1–G5`)

| Guard | Incident Prevented | Mandatory Invariant |
| :---: | :--- | :--- |
| **`G1`** | `ops-11x` `certify_11x_gate` failure after `v1.1.2` release | Always preserve `## [Unreleased]` above newly cut `## [X.Y.Z]` entries in `CHANGELOG.{md,es.md}`. |
| **`G2`** | `mcp-mikrotik-rest` `qa-e2e` & `qa-pack` CI failure after `base-node-ionic:26` rotation | Pin `playwright-core` + `@axe-core/playwright` in `devDependencies` (`pnpm-lock.yaml`) matching `mcr.microsoft.com/playwright` digest, and use `pnpm pack` under `npm-shield.sh`. |
| **`G3`** | `HostGrid` `test-e2e-stack` & `HostGrid Release` failure on `v0.3.1` | Explicitly bind-mount `-v "$TMP_DIR:$TMP_DIR"` whenever ephemeral E2E helpers write outside `$ROOT_DIR`, and wire all fail-closed production env vars (`HOSTGRID_AUDIT_HMAC_KEY`) into `docker-compose.integration.yml` and `validate-compose`. |
| **`G4`** | `mygit` clean-checkout `verificar-secretos.sh` & `qa-integration` failures | Construct synthetic secret test fixtures dynamically (or annotate `# qa-secret-fixture-ok`) and pass `--no-cov` on single-test integration targets when global `--cov-fail-under=95` is enforced in `qa-unit`. |
| **`G5`** | Launchpad PPA `mygit` `2.5.1-1` drift & Ubuntu 24.04 `setuptools` incompatibility | Sync Launchpad Git mirrors (`bzr/*`) on every runtime release while preserving Ubuntu `24.04` `setuptools>=61.0` and `PYBUILD_DISABLE=test` rules. |
