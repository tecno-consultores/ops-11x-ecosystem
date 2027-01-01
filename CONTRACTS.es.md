<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🔐 Registro de Contratos Compartidos y Aislamiento de Licencias (`CONTRACTS.es.md`) — `ops-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](CONTRACTS.md) · **Español (Espejo 1:1)**

**Alcance:** Fuente única de verdad para todos los contratos de artefactos entre repositorios, fronteras de propiedad sin solapamientos, deprecaciones heredadas, canales de publicación, aislamiento de licencias (`MIT` vs `GPL-3.0-only` vs `GPL-2.0-only`) y guardas permanentes anti-regresión en la familia Ops-11X.  
**Cola de Ejecución:** [ROADMAP.es.md](ROADMAP.es.md)

---

## 📋 Matriz Maestra de Contratos Compartidos

Leyenda de estado: `🟡 Planificado` · `✅ Congelado` (esquema/contrato verificado offline en productor y consumidor).

| Contrato / Artefacto | Productor | Consumidor(es) | Versión | Invariantes y Guardas Clave | Estado |
| :--- | :--- | :--- | :---: | :--- | :---: |
| Ledgers Congelados `QA-11X ↔ Ops-11X` (`contracts/v1.{0,1}.0-freeze.json`, `contracts/v2.0.0-freeze.json`) | `qa-11x`, `ops-11x` (`v2.0.0` → `v2.1.2`) | `ops-11x` (`deploy_gate`, `verify_deploy`, MCP `9` tools) | `"1.0.0"` / `"1.1.0"` / `"2.0.0"` | Preserva `v1.0.0` y `v1.1.0` intactos; congela el techo `v2.0.0` de `9` tools MCP (`verify_live_deployment`), `schema_version: "2.0"` (`ghcr`, `ssh_forced_command`), OpenTofu solo nube, `.cosign.bundle` fail-closed y `--dr-receipt` | ✅ Congelado (`ops-11x v2.1.2`) |
| **Contrato de Aprovisionamiento Curado Proxmox, PDM 1.0 GA y Guest Blueprints** (`proxmox_provision_guest`, Federación RO PDM, `proxmox_export_guest_blueprint` / `proxmox_guest_manifest v1.0`, ADR-0009 + ADR-0010) | `mcp-proxmox-rest` (`v2.2.0` → `v3.2.0`) | Agentes IA, `ops-11x` (`provisioner: "mcp-proxmox-rest"`), `HostGrid` | `"3.2.0"` | `30` tools MCP (`24` no mutantes RO/plan/export/docs + `6` mutaciones opt-in; cero endpoints `DELETE` de guests), 100% `PVEAPIToken`/`PBSAPIToken`/`PDMAPIToken`, federación solo lectura PDM 1.0 GA (`REQ-124..REQ-126`), manifiesto canónico `proxmox_guest_manifest` `v1.0` (`0600` + `.sha256` `O_EXCL` confinado en `PROXMOX_MANIFEST_DIR`, RBAC dual `proxmox:read` + `proxmox:audit`/`proxmox:mutate` para `write_file: true`, compuerta `decommission_gate` agnóstica a PBS con `pbs_verified`/`pve_vzdump`/`allow_stateless` bloqueando `protection=1`/tags protegidos/`TEMPLATE_GUEST`, `sanitize_network` opcional RFC 5737/3849, `export_manifest` en `proxmox_provision_guest`, deriva por guest en `proxmox_diff_config`, `REQ-127..REQ-135`), plantillas/imágenes oficiales Ubuntu 26.04, Safe Mode v2 + `PlanStore` (`REQ-109` estricto `uid === owner`), entrega detenida Docker-LXC (`start: 0` + `manual_next_step`), `pbs_backup_coverage` y `UPID_TIMEOUT` no destructivo | ✅ Congelado (`v3.2.0`) |
| **Federation Bundle v1 Proxmox → HostGrid** (`<target>.federation.json` + `.sha256`) | `mcp-proxmox-rest` | `HostGrid` | `"1.0"` | Intercambio local `0600` correlacionando FQDNs de hipervisores PVE con inventarios de parcheo Linux en HostGrid; `0` acoplamiento de código (`MIT` → `GPL-3.0-only`); certificado offline vía `tests/test_federation_e2e.unit.py` | ✅ Congelado (`v3.2.0`) |
| **SARIF 2.1.0 HostGrid → Hub / Ops** (`export_host_report` / `GET /api/v1/reports/hosts/{id}?format=sarif`) | `HostGrid` | `ops-11x`, `qa-11x-hub` | `"2.1.0"` | SARIF redactado `SEC-06` (`0` secretos ni fragmentos de código), `0` credenciales compartidas, `0` acoplamiento de código (`GPL-3.0-only` → `MIT`); certificado offline vía `tests/test_federation_e2e.unit.py` | ✅ Congelado (`v0.3.3`) |
| **Manifiestos Official MCP Registry** (`server.json` + `.claude-plugin/` + `gemini-extension.json` + `*.calm.json`) | `ops-11x`, `mcp-proxmox-rest`, `mcp-mikrotik-rest`, `mcp-nginx-proxy-manager`, `mcp-dockerhub-rest` | Official MCP Registry, `npmjs`, clientes IDE | Paridad SemVer | Paridad exacta de versión en todos los manifiestos, `description <= 100` chars en `server.json`, política `npmjs`-only en MCPs standalone | ✅ Congelado |
| **Laboratorios Ground-Truth (`QA-LAB-11X-STD`)** (`run-lab.sh --json all`) | `ops-11x-lab` (`8/8`), `myapt-lab` (`35/35`), `mcp-proxmox-lab` (`9/9`), `hostgrid-lab` (`7/7`), `mcp-mikrotik-lab` (`7/7`), `mcp-nginx-proxy-manager-lab` (`6/6`), `mcp-dockerhub-lab` (`7/7`), `mygit-lab` (`6/6`) | Todos los repos hermanos, `docs-11x` | `"2.2.0"` | `85/85` escenarios PASS offline en `8/8` laboratorios, `--network none --read-only --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`, montaje upstream `:ro`, `--json <= 2 KB`, `0` ANSI, Zero-Footprint SHA-256 | ✅ Congelado (`v2.2.0`) |
| **Payloads `.deb` en Launchpad y Bootstrap DEB822 Nativo** (`ppa:sinfallas/stuff`) | `ops-11x` (`2.1.2-1`), `midocker` (`0.2.2-1`), `myapt` (`0.2.2-1`), `HostGrid` (`0.3.3-1`), `mygit` (`2.6.1-1`) | Hosts Ubuntu `24.04` (`noble`) y `26.04` (`resolute`) | DEB822 | `/etc/apt/sources.list.d/sinfallas-stuff.sources` + `/etc/apt/keyrings/sinfallas-stuff.asc` (`6CBDF4AC1D98F36A67068B77AF4A89A7FBBEBFF2`); cero `software-properties-common` / `add-apt-repository`; cero publicación `.deb` por GitHub Actions | ✅ Congelado |
| **Guardia Anti-Regresión Pre-Release y Verificador de Federación** (`scripts/pre_release_guard.py`) | `ops-11x-ecosystem` (`v2.0.0`) | Los `17` repositorios Ops-11X y espejos `bzr/*` | `"2.0.0"` | Verificación offline determinista de `G1–G5` + `LIC-ISO` de aislamiento de licencias y federación encadenada Proxmox → HostGrid → Ops-11X SARIF | ✅ Congelado (`v2.0.0`) |
| **Buzón Single-Writer de Documentación (`docs-11x/propuestas/*.md`)** | Todos los repos Ops-11X | `tecno-consultores/docs-11x` | `SEC-06` | Los agentes hermanos nunca editan archivos rastreados en `docs-11x`; las actualizaciones verificadas EN/ES se depositan en `docs-11x/propuestas/YYYY-MM-DD-<project>-<slug>.md` | ✅ Congelado |

---

## ⚖️ Matriz de Propiedad Sin Solapamientos y Aislamiento de Licencias (`REQ-ECO-005` / `REQ-ECO-008`)

| Dominio de Propiedad | Propietario Canónico | Licencia | Frontera de Integración (`0` Imports de Runtime entre Licencias) |
| :--- | :--- | :---: | :--- |
| **Aprovisionamiento Proxmox On-Prem, PDM 1.0 GA, Guest Blueprints y Cobertura PBS** | `mcp-proxmox-rest` (`v3.2.0`, `30` tools) | `MIT` | API REST (`PVEAPIToken`/`PBSAPIToken`/`PDMAPIToken`), Safe Mode v2 `PlanStore` (`REQ-109`), `proxmox_guest_manifest v1.0` (`PROXMOX_MANIFEST_DIR`, ADR-0010, cero `DELETE` de guests), Federation Bundle v1 JSON |
| **IaC Nube (OpenTofu AWS/Azure), Blueprints CI/CD, Deploy Gate y `verify-deploy`** | `ops-11x` (`v2.1.2`, `9` tools MCP) + `ops-11x-{target,runner}-host` (`2.1.2-1`) | `MIT` | Contratos congelados JSON/SARIF, SSH `ForceCommand`, YAML GitHub Actions y GitLab CI |
| **Aprovisionamiento APT DEB822 Nativo Día 0/1** | `myapt` (`v0.2.2`, PPA Launchpad `ppa:sinfallas/stuff`) y `myapt-lab` | `MIT` | Binario CLI externo (`0` acoplamiento de código hacia paquetes copyleft) |
| **Metapaquete Motor Docker y Tooling IA** | `midocker` (`0.2.2-1`, PPA Launchpad `ppa:sinfallas/stuff`) | `GPL-2.0-only` | Paquete `.deb` independiente (`Depends:` mantiene `docker-model-plugin`, `cagent`, `docker-sbx`); `0` imports en repos MIT |
| **CLI GitOps Seguro para IA** | `mygit` (`v2.6.1`) y `mygit-lab` (`v1.1.0`, `sinfallas/*`) | `GPL-2.0-only` | Invocado estrictamente como binario CLI externo (`mygit --json`, `QA-GIT-GATE-01`); `0` imports de código |
| **Parcheo Linux Día 2, CVEs Offline y Deriva** | `HostGrid` (`v0.3.3`) y `hostgrid-lab` (`v1.1.0`) | `GPL-3.0-only` | Se comunica con repos `MIT` únicamente vía Federation Bundle JSON, SARIF 2.1.0 y contratos HTTP/CLI (`0` librerías compartidas) |
| **MCPs de Red, Proxy de Borde y Registro + Plano de Control / Portal** | `mcp-mikrotik-rest` (`v3.1.1`, `30` tools), `mcp-nginx-proxy-manager` (`v1.3.0`, `40` tools), `mcp-dockerhub-rest` (`v1.3.0`, `37` tools), `ops-11x-ecosystem` (`v2.2.0`), `ops-11x-website` | `MIT` | MCPs standalone solo-`npmjs` y repositorios estáticos/de gobernanza |

---

## 🗑️ Registro de Deprecación de Paquetes Heredados (`REQ-ECO-009`)

| Artefacto Deprecado | Estado | Reemplazo Canónico |
| :--- | :---: | :--- |
| **`precicd` (`inicio -i instalar`)** | Deprecado para nuevos despliegues Ops-11X | DEB822 nativo `ppa:sinfallas/stuff` + `myapt` + `midocker` + `ops-11x-target-host` / `ops-11x-runner-host` |
| **`cicd` (`deploy` / `rundeploy` / `expect`)** | Deprecado para nuevos despliegues Ops-11X | `ops-11x` GitLab CI (`standalone` / `include`) + GitHub Actions CD + `ops-11x-deploy-gate` |
| **Ansible / Semaphore y `bpg/proxmox`** | Retirado (`ops-11x v2.0.0`, ADR-0002) | `mcp-proxmox-rest v2.2.0` + OpenTofu solo AWS/Azure + paquetes `.deb` de rol |

---

## 📦 Matriz Autoritativa de Canales de Distribución

| Repositorio / Paquete | PyPI | npmjs + MCP Registry | Docker Hub | GitHub Releases | Launchpad PPA (`ppa:sinfallas/stuff`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`ops-11x`** | `ops-11x` (`2.1.2`) | `@sinfallas/mcp-ops-11x` (`2.1.2`) | `sinfallas/base-ops-11x:2.1.1` (`amd64`/`arm64`) | `v2.1.2` | `ops-11x-{target,runner}-host` (`2.1.2-1`) |
| **`myapt`** | — | — | — | `v0.2.2` | `myapt` (`0.2.2-1`, `noble`/`resolute`) |
| **`midocker`** | — | — | — | — | `midocker` (`0.2.2-1`, `noble`/`resolute`) |
| **`HostGrid`** | — | — *(`hostgrid-mcp` embebido)* | `sinfallas/hostgrid-{server,web,relay}:0.3.3` (`amd64`/`arm64`) | `v0.3.3` (binarios estáticos, SBOM) | `hostgrid-{agent,relay}` (`0.3.3-1`, `noble`/`resolute`) |
| **`mcp-proxmox-rest`** | — | `@sinfallas/mcp-proxmox-rest` (`3.2.0`) | — *(`npmjs`-only)* | `v3.2.0` | — |
| **`mcp-mikrotik-rest`** | — | `@sinfallas/mcp-mikrotik-rest` (`3.1.1`) | — *(`npmjs`-only)* | `v3.1.1` | — |
| **`mcp-nginx-proxy-manager`** | — | `@sinfallas/mcp-nginx-proxy-manager` (`1.3.0`) | — *(`npmjs`-only)* | `v1.3.0` | — |
| **`mcp-dockerhub-rest`** | — | `@sinfallas/mcp-dockerhub-rest` (`1.3.0`) | — *(`npmjs`-only)* | `v1.3.0` | — |
| **`mygit`** | `mygit-cli` (`2.6.1`) | — | — | `v2.6.1` | `mygit` (`2.6.1-1`, `noble`/`resolute`) |

---

## 🛡️ Guardas Permanentes Anti-Regresión en CI y Releases (`G1–G5`)

| Guarda | Incidente Prevenido | Invariante Obligatorio |
| :---: | :--- | :--- |
| **`G1`** | Fallo de `certify_11x_gate` en `ops-11x` tras cortar release | Preservar siempre `## [Unreleased]` encima de cada nueva sección `## [X.Y.Z]` en `CHANGELOG.{md,es.md}`. |
| **`G2`** | Fallo de `qa-e2e` y `qa-pack` en `mcp-mikrotik-rest` tras rotación de `base-node-ionic:26` | Fijar `playwright-core` + `@axe-core/playwright` en `devDependencies` (`pnpm-lock.yaml`) alineados al digest de `mcr.microsoft.com/playwright` y usar `pnpm pack` bajo `npm-shield.sh`. |
| **`G3`** | Fallo de `test-e2e-stack` y `HostGrid Release` en `v0.3.1` | Montar explícitamente `-v "$TMP_DIR:$TMP_DIR"` cuando helpers E2E escriban fuera de `$ROOT_DIR` y cablear toda variable fail-closed de producción (`HOSTGRID_AUDIT_HMAC_KEY`) en `docker-compose.integration.yml` y `validate-compose`. |
| **`G4`** | Fallo en checkout limpio de `verificar-secretos.sh` y `qa-integration` en `mygit` | Construir dinámicamente los fixtures sintéticos de secretos (o anotar `# qa-secret-fixture-ok`) y pasar `--no-cov` en targets de integración aislados cuando `--cov-fail-under=95` ya se exige en `qa-unit`. |
| **`G5`** | Deriva en PPA Launchpad y regresiones de empaquetado Ubuntu `24.04`/`26.04` | Sincronizar espejos Git de Launchpad (`bzr/*`) en cada release de runtime/payload (`midocker`, `myapt`, `mygit`, `ops-11x-{target,runner}-host`), verificar offline con `dpkg-buildpackage` + `lintian` y preservar compatibilidad Ubuntu `24.04`/`26.04`. |
