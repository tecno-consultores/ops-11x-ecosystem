<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🔐 Registro de Contratos Compartidos y Aislamiento de Licencias (`CONTRACTS.es.md`) — `ops-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](CONTRACTS.md) · **Español (Espejo 1:1)**

**Alcance:** Fuente única de verdad para todos los contratos de artefactos entre repositorios, canales de publicación, fronteras de aislamiento de licencias (`MIT` vs `GPL-3.0-only` vs `GPL-2.0-only`) y guardas permanentes anti-regresión en los `13` repositorios de la familia Ops-11X.  
**Cola de Ejecución:** [ROADMAP.es.md](ROADMAP.es.md)

---

## 📋 Matriz Maestra de Contratos Compartidos

Leyenda de estado: `🟡 Planificado` · `✅ Congelado` (esquema/contrato verificado offline en productor y consumidor).

| Contrato / Artefacto | Productor | Consumidor(es) | Versión | Invariantes y Guardas Clave | Estado |
| :--- | :--- | :--- | :---: | :--- | :---: |
| Ledgers Congelados `QA-11X ↔ Ops-11X` (`contracts/v1.{0,1}.0-freeze.json`) | `qa-11x` (`qa-testing-blueprints`), `qa-11x-fleet-sync` | `ops-11x` (`engine/deploy_gate.py`, `ops-11x-qa-gate.yml`) | `"1.0.0"` / `"1.1.0"` | Enum congelado `"APTO PARA MERGE"\|"BLOQUEADO"`, `attestation_sha256` canónico, `worktree_clean: true`, `.cosign.bundle` fail-closed y `OPS11X_REQUIRE_HMAC=true`, `--dr-receipt` obligatorio | ✅ Congelado (`ops-11x v1.1.2`) |
| **Federation Bundle v1 Proxmox → HostGrid** (`<target>.federation.json` + `.sha256`) | `mcp-proxmox-rest` | `HostGrid` | `"1.0"` | Intercambio local `0600` correlacionando FQDNs de hipervisores PVE con inventarios de parcheo Linux en HostGrid; `0` acoplamiento de código (`MIT` → `GPL-3.0-only`) | ✅ Congelado (`v1.2.1`) |
| **SARIF 2.1.0 HostGrid → Hub / Ops** (`export_host_report` / `GET /api/v1/reports/hosts/{id}?format=sarif`) | `HostGrid` | `ops-11x`, `qa-11x-hub` | `"2.1.0"` | SARIF redactado `SEC-06` (`0` secretos ni fragmentos de código), `0` credenciales compartidas, `0` acoplamiento de código (`GPL-3.0-only` → `MIT`) | ✅ Congelado (`v0.3.2`) |
| **Manifiestos Official MCP Registry** (`server.json` + `.claude-plugin/` + `gemini-extension.json` + `*.calm.json`) | `ops-11x`, `mcp-proxmox-rest`, `mcp-mikrotik-rest`, `mcp-nginx-proxy-manager` | Official MCP Registry, `npmjs`, clientes IDE | Paridad SemVer | Paridad exacta de versión en los `6` manifiestos, `description <= 100` chars en `server.json`, política `npmjs`-only en MCPs standalone | ✅ Congelado |
| **Laboratorios Ground-Truth (`QA-LAB-11X-STD`)** (`run-lab.sh --json all`) | `ops-11x-lab`, `hostgrid-lab`, `mcp-proxmox-lab`, `mcp-mikrotik-lab`, `mygit-lab` | Todos los repos hermanos, `docs-11x` | `"1.0.0"` | `32/32` escenarios PASS, `--network none --read-only --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`, montaje upstream `:ro`, `--json <= 2 KB`, `0` ANSI, Zero-Footprint SHA-256 | ✅ Congelado (`v1.0.0`) |
| **Payloads y Espejos `.deb` en Launchpad** (`MANIFEST.json` / `bzr/*`) | `ops-11x` (`packaging/deb-payloads/`), `mygit` (`debian/`) | Launchpad PPA `ppa:sinfallas/stuff` (`noble`, `resolute`) | `1.1.0-1` / `2.5.2-1` | Payloads limpios verificados + `MANIFEST.json`; cero GitHub Actions publicando `.deb` a APT; compatibilidad `setuptools>=61.0` para Ubuntu 24.04 preservada en espejo Launchpad de `mygit` | ✅ Congelado |
| **Buzón Single-Writer de Documentación (`docs-11x/propuestas/*.md`)** | Los `13` repos Ops-11X | `tecno-consultores/docs-11x` | `SEC-06` | Los agentes hermanos nunca editan archivos rastreados en `docs-11x`; las actualizaciones verificadas EN/ES se depositan en `docs-11x/propuestas/YYYY-MM-DD-<project>-<slug>.md` | ✅ Congelado |

---

## ⚖️ Fronteras de Aislamiento de Licencias (`MIT` ↔ `GPL-3.0-only` ↔ `GPL-2.0-only`)

| Zona de Licencia | Repositorios | Política de Acoplamiento |
| :--- | :--- | :--- |
| **`MIT`** | `ops-11x-ecosystem`, `ops-11x`, `ops-11x-lab`, `mcp-proxmox-rest`, `mcp-proxmox-lab`, `mcp-mikrotik-rest`, `mcp-mikrotik-lab`, `mcp-nginx-proxy-manager`, `ops-11x-website` | El motor core, los adaptadores MCP y el portal web mantienen licencia permisiva (`MIT`). |
| **`GPL-3.0-only`** | `HostGrid`, `hostgrid-lab` | Plano de control Día 2 y su laboratorio; se integra con repos `MIT` estrictamente por contratos desacoplados JSON/SARIF/HTTP/CLI (`0` librerías compartidas ni código vendoreado). |
| **`GPL-2.0-only`** | `mygit`, `mygit-lab` (`sinfallas/*`) | Peer personal independiente de tooling GitOps gobernado bajo el mismo estándar empresarial QA-11X; se invoca estrictamente como binario CLI externo (`0` imports de código). |

---

## 📦 Matriz Autoritativa de Canales de Distribución

| Repositorio | PyPI | npmjs + MCP Registry | Docker Hub | GitHub Releases | Launchpad PPA (`ppa:sinfallas/stuff`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`ops-11x`** | `ops-11x` (`1.1.2`) | `@sinfallas/mcp-ops-11x` (`1.1.2`) | `sinfallas/base-ops-11x:1.1.2` | `v1.1.2` | `ops-11x-{target,runner}-host` (`1.1.0-1`) |
| **`HostGrid`** | — | — *(`hostgrid-mcp` embebido)* | `sinfallas/hostgrid-{server,web,relay}:0.3.2` (`amd64`/`arm64`) | `v0.3.2` (`17` artefactos: binarios, `.deb`/`.rpm`, SBOM) | — |
| **`mcp-proxmox-rest`** | — | `@sinfallas/mcp-proxmox-rest` (`1.2.1`) | — *(`npmjs`-only)* | `v1.2.1` | — |
| **`mcp-mikrotik-rest`** | — | `@sinfallas/mcp-mikrotik-rest` (`2.0.1`) | — *(`npmjs`-only)* | `v2.0.1` | — |
| **`mcp-nginx-proxy-manager`** | — | `@sinfallas/mcp-nginx-proxy-manager` (`1.0.0`) | — *(`npmjs`-only)* | `v1.0.0` | — |
| **`mygit`** | `mygit-cli` (`2.5.2`) | — | — | `v2.5.2` | `mygit` (`2.5.2-1`, `noble`/`resolute`) |

---

## 🛡️ Guardas Permanentes Anti-Regresión en CI y Releases (`G1–G5`)

| Guarda | Incidente Prevenido | Invariante Obligatorio |
| :---: | :--- | :--- |
| **`G1`** | Fallo de `certify_11x_gate` en `ops-11x` tras release `v1.1.2` | Preservar siempre `## [Unreleased]` encima de cada nueva sección `## [X.Y.Z]` en `CHANGELOG.{md,es.md}`. |
| **`G2`** | Fallo de `qa-e2e` y `qa-pack` en `mcp-mikrotik-rest` tras rotación de `base-node-ionic:26` | Fijar `playwright-core` + `@axe-core/playwright` en `devDependencies` (`pnpm-lock.yaml`) alineados al digest de `mcr.microsoft.com/playwright` y usar `pnpm pack` bajo `npm-shield.sh`. |
| **`G3`** | Fallo de `test-e2e-stack` y `HostGrid Release` en `v0.3.1` | Montar explícitamente `-v "$TMP_DIR:$TMP_DIR"` cuando helpers E2E escriban fuera de `$ROOT_DIR` y cablear toda variable fail-closed de producción (`HOSTGRID_AUDIT_HMAC_KEY`) en `docker-compose.integration.yml` y `validate-compose`. |
| **`G4`** | Fallo en checkout limpio de `verificar-secretos.sh` y `qa-integration` en `mygit` | Construir dinámicamente los fixtures sintéticos de secretos (o anotar `# qa-secret-fixture-ok`) y pasar `--no-cov` en targets de integración aislados cuando `--cov-fail-under=95` ya se exige en `qa-unit`. |
| **`G5`** | Deriva `2.5.1-1` en PPA Launchpad de `mygit` e incompatibilidad `setuptools` en Ubuntu 24.04 | Sincronizar espejos Git de Launchpad (`bzr/*`) en cada release de runtime preservando `setuptools>=61.0` y `PYBUILD_DISABLE=test` para Ubuntu `24.04`. |
