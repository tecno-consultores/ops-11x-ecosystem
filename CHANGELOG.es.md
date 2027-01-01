<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 📜 Registro Global de Cambios del Ecosistema (`CHANGELOG.es.md`) — `ops-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](CHANGELOG.md) · **Español (Espejo 1:1)**

Todos los cierres de olas a nivel de familia, congelaciones de contratos multi-repo e hitos de gobernanza de la **Familia Ops-11X de Infraestructura Soberana y Tooling** se documentan aquí siguiendo [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y [Versionado Semántico](https://semver.org/lang/es/).

## [Unreleased]

## [2.2.0] - 2027-01-01

### Añadido
- **Guest Blueprints bajo Demanda, Manifiestos de Aprovisionamiento y Pre-Delete Tombstones en Proxmox (`mcp-proxmox-rest v3.2.0` + `mcp-proxmox-lab v1.5.0`):**
  - Sincronizados los manifiestos del plano de control (`README.{md,es.md}`, `CONTRACTS.{md,es.md}`, `ROADMAP.{md,es.md}`, `llms.txt` y `architecture/ops-11x-ecosystem.calm.json`) con **`@sinfallas/mcp-proxmox-rest v3.2.0`** (`MIT`, tag `v3.2.0` @ `714af2e`, `main` @ `a7b0a43`, `ADR-0010`, `SPEC-V320-GUEST-BLUEPRINTS-AND-PREDELETE-TOMBSTONES`, `REQ-127..REQ-135`, construido sobre `v3.1.0` PDM 1.0 GA) publicado en vivo en GitHub Releases, npmjs (`@sinfallas/mcp-proxmox-rest@3.2.0`) y Official MCP Registry (`io.github.tecno-consultores/mcp-proxmox-rest@3.2.0`):
    - Ampliado el catálogo MCP de `29` → **`30` herramientas** (`24` no mutantes RO/plan/export/docs + `6` mutaciones opt-in Safe Mode v2; preservando cero endpoints `DELETE` de guests por ADR-0009 + ADR-0010).
    - Congelada la herramienta #30 **`proxmox_export_guest_blueprint`** (perfiles `full` `30`, `sre-ro` `16`, `secops-audit` `13`, `vmware-migration` `14`; solo PVE; RBAC dual `proxmox:read` en memoria y `proxmox:audit`/`proxmox:mutate` para `write_file: true`) emitiendo manifiestos canónicos `proxmox_guest_manifest` `v1.0` (`0600` + `.sha256` `O_EXCL` confinados en `PROXMOX_MANIFEST_DIR`) con grafo PVE + `vzdump` nativo + PBS, compuerta `decommission_gate` agnóstica a PBS (`pbs_verified`, `pve_vzdump`, `allow_stateless`; bloqueando `protection=1`, tags protegidos y `template=1` `TEMPLATE_GUEST`), redacción `SEC-06` y sanitización opcional RFC 5737/3849 `sanitize_network: true`.
    - Registrado soporte opt-in `export_manifest`/`manifest_subdir`/`filename`/`workload_metadata` en **`proxmox_provision_guest`** (`REQ-133`, `dry_run` + `live`) y deriva por guest `drift_baseline` en **`proxmox_diff_config`** (`REQ-134`, `PROXMOX_BASELINE_DIR`/`PROXMOX_MANIFEST_DIR`, rechazo fail-closed de `sanitized_network: true`).
    - Verificada la certificación QA-11X Enterprise: `50/50` suites (`256/256` pruebas, `99.09%` líneas / `97.38%` ramas / `99.60%` funciones, `59/59 >= 95%`), `33/33` módulos Stryker `>= 80%` MSI (`mcp-runtime` `87.36%`: `guestBlueprint.ts` `89.55%`, `guestBlueprintSanitizer.ts` `90.86%`), `30/30` TLS 1.3 Compose E2E + `20` BDD, `8/8` BATS, `0` DAST, `3/11` Promptfoo, `5/5` Chaos, `0` Trivy HIGH/CRITICAL, Graphify `3,211` nodos / `9,100` aristas, CALM `13/12/3` y `certify_11x_gate` PASS.
  - Sincronizado **`mcp-proxmox-lab v1.5.0`** (`MIT`, tag y `main` @ `7e53f79`, GitHub Release `v1.5.0`) añadiendo el 9.º escenario offline Ground-Truth **`09-guest-blueprints-and-predelete`** (conservando `08-pdm-1-ga-federation`): `9/9` escenarios offline PASS + `3/3` `lab-selftest` + `4/4` `live-e2e-selftest` + CALM `4/3/3` + `certify_11x_gate` PASS, elevando la línea base familiar de laboratorios Ground-Truth de `84/84` → **`85/85` escenarios offline PASS** (`8/8` labs).

## [2.1.1] - 2027-01-01

### Cambiado
- **Paridad del Plano de Control y Alineación QA-11X v3.32 (`v2.1.1`):**
  - Sincronizados los documentos autoritativos del plano de control (`README.{md,es.md}`, `CONTRACTS.{md,es.md}`, `ROADMAP.{md,es.md}`, `llms.txt` y `architecture/ops-11x-ecosystem.calm.json`) con todas las versiones publicadas en vivo en GitHub Releases, npmjs, Official MCP Registry, PyPI, Docker Hub y Launchpad PPA (`ppa:sinfallas/stuff`):
    - **`mcp-mikrotik-rest v3.1.1`** (singletons curados RouterOS v7.13–7.25+, allowlist booleano estricto `on-link`, diagnóstico headless de elicitation y `approval_mode` en `doctor`, `REQ-321..REQ-323`) + **`mcp-mikrotik-lab v1.2.1`** (`12/12` BATS, `9/9` Node, `7/7` escenarios Ground-Truth offline PASS).
    - **`mygit v2.6.1`** (`PyPI mygit-cli 2.6.1`, Launchpad `mygit 2.6.1-1`, nuevos GitHub Releases `v2.6.0` y `v2.6.1`, `mygit-lab v1.1.0` `6/6` PASS).
    - **`midocker 0.2.2-1`** en Launchpad PPA (rotación de logs `daemon.json` `0.2.1-1` y provisión segura de usuarios humanos `/home/*` UID `>= 1000` al grupo `docker` `0.2.2-1`).
    - **`ops-11x v2.1.2`** con imagen multi-arquitectura en Docker Hub **`sinfallas/base-ops-11x:2.1.1`** y **`HostGrid v0.3.3`** con paquetes Launchpad PPA **`hostgrid-{agent,relay} 0.3.3-1`**.
  - Actualizada la arquitectura `architecture/ops-11x-ecosystem.calm.json` a `QA-11X v3.32` (`v2.1.1`) y depositadas propuestas actualizadas Single-Writer en `docs-11x/propuestas/` y `ops-11x-website/propuestas/`.

## [2.1.0] - 2027-01-01

### Añadido
- **Wave 4.1 — Federación Solo Lectura Proxmox Datacenter Manager (PDM) 1.0 GA (`mcp-proxmox-rest v3.1.0` + `mcp-proxmox-lab v1.4.0`):**
  - Promoción de PDM desde vista preliminar experimental a GA (`SPEC-V310-PDM-GA-FEDERATION`, `REQ-124..REQ-126`): colector dedicado `pdmCollector.ts`, autenticación nativa `PDMAPIToken` sobre TLS 1.3 (`8443`), correlación `/api2/json/{remotes,resources,ceph,sdn}`, agregación del peor estado Ceph, guía RBAC Auditor ante HTTP `403` y rechazo fail-closed de `allow_writes: true` — publicado en vivo en npmjs + Official MCP Registry (`244/244` pruebas, `99.00%` líneas, `80.68%` MSI Stryker en `pdmCollector.ts`).
  - Ampliado `mcp-proxmox-lab` a `v1.4.0` con el escenario `08-pdm-1-ga-federation` (`8/8` escenarios offline PASS + `3/3` `lab-selftest` + `4/4` `live-e2e-selftest`).
- **Wave 4.2 — Comparación SBOM/Attestations OCI v1.1 y Multi-Registry Opt-In (`mcp-dockerhub-rest v1.3.0` + `mcp-dockerhub-lab v1.2.0`):**
  - Entregada `SPEC-V130-SBOM-DIFF-AND-OCI-OPTIN` (`REQ-031..REQ-033`): herramienta solo lectura #37 `hub_diff_sbom_attestations` en `sre-ro` (`20/29/36/37` por perfil, CLI `tag sbom-diff`, comparación CycloneDX/SPDX/DSSE `<= 2 MiB`, OCI 1.1 Referrers + embebidos + fallback `sha256-<hex>`) y `DOCKERHUB_OCI_EXTRA_REGISTRIES` estrictamente opt-in (`GHCR`, `Zot`, `Harbor`, vacío por defecto) con validación anti-SSRF del realm `WWW-Authenticate: Bearer` — publicado en vivo en npmjs + Official MCP Registry (`87/87` pruebas, `99.71%` líneas, `84.44%` MSI Stryker en `29` módulos).
  - Ampliado `mcp-dockerhub-lab` a `v1.2.0` con el escenario `07-sbom-diff-and-optin-oci-v11` (`7/7` escenarios offline PASS, `23/23` BATS, `4/4` pruebas Node).
- **Paridad del Ecosistema y Laboratorios:** Publicado `@sinfallas/mcp-nginx-proxy-manager@1.3.0` en vivo en npmjs + Official MCP Registry, lanzado `ops-11x-lab v1.2.1` (`8/8` BATS, `8/8` Ground-Truth PASS), elevando la línea base a **`8/8` laboratorios Ground-Truth (`84/84` escenarios offline PASS)**, actualizados FINOS CALM (`8/8/5`) y `llms.txt`, y depositadas propuestas Wave 4 Single-Writer en `docs-11x/propuestas/` y `ops-11x-website/propuestas/`.

## [2.0.0] - 2026-12-31

### Añadido
- **Graduación de Ola 2 y Ola 3 (Lanzamiento del Ecosistema `v2.0.0`):**
  - Publicado **Paso `2.1` de Ola 2** — nuevo laboratorio Ground-Truth independiente `QA-LAB-11X-STD` [`tecno-consultores/mcp-nginx-proxy-manager-lab`](https://github.com/tecno-consultores/mcp-nginx-proxy-manager-lab) (`v1.0.0`, `6/6` escenarios adversariales offline), ampliando la cobertura a **`8/8` laboratorios Ground-Truth (`82/82` escenarios offline PASS)**.
  - Codificado **Paso `2.2` de Ola 2** — guardia determinista anti-regresión pre-release (`scripts/pre_release_guard.py`) que verifica `G1–G5` (`## [Unreleased]`, paridad `pnpm`/digests, montajes/variables de contenedores, disciplina de fixtures sintéticos y sincronización Launchpad PPA) junto con `LIC-ISO` de aislamiento de licencias.
  - Certificado **Paso `2.3` de Ola 2** — suite E2E encadenada offline de federación (`tests/test_federation_e2e.unit.py`) demostrando `mcp-proxmox-rest` Federation Bundle v1 (`.federation.json` + `.sha256`) → `HostGrid` SARIF 2.1.0 (redactado `SEC-06`) → consumo en `ops-11x` con `0` credenciales reales y `0` imports de código entre licencias.
  - Completado **Paso `3.6` de Ola 3** y todos los lanzamientos menores/parche del ecosistema: `ops-11x v2.1.2` (PyPI, npmjs, MCP Registry, Launchpad `ops-11x-{target,runner}-host 2.1.2-1`), `myapt v0.2.2` + `myapt-lab v0.2.2` (`35/35` PASS, Launchpad `0.2.2-1`), `HostGrid v0.3.3` + `hostgrid-lab v1.1.0` (`7/7` PASS), `mcp-proxmox-rest v3.0.2` (`REQ-109` estricto `uid === owner`, npmjs + MCP Registry), `mcp-mikrotik-rest v3.1.0` (`30` tools incl. `mikrotik_plan_maintenance_waves`, `doh`/`vrf`/`ipv6_nd`, paridad CIS IPv6, mTLS cliente, OIDC JWKS, npmjs + MCP Registry) + `mcp-mikrotik-lab v1.2.0` (`7/7` PASS), `mcp-nginx-proxy-manager v1.3.0` (`40` tools incl. `npm_batch_fleet_audit`, OIDC JWKS con DNS fijado), `mcp-dockerhub-rest v1.2.1` + `mcp-dockerhub-lab v1.1.0` (`6/6` PASS, npmjs + MCP Registry), `mygit v2.5.3` + `mygit-lab v1.1.0` (`6/6` PASS) y `ops-11x-lab v1.2.0` (`8/8` PASS).
  - Actualizada `architecture/ops-11x-ecosystem.calm.json` a `QA-11X v3.30`, rotado el digest Python fijado en `docker-compose.qa.yml`, graduadas Ola 2 y Ola 3 fuera de `ROADMAP.{md,es.md}` y depositadas propuestas bilingües Single-Writer en `docs-11x/propuestas/` y `ops-11x-website/propuestas/`.

## [1.1.0] - 2026-12-24

### Añadido
- **Ola 3 — Stack Híbrido Simplificado y Despliegue E2E por Agentes IA (`SPEC-OPS-ECOSYSTEM-WAVE3`, `REQ-ECO-007..012`):**
  - Promovida `docs/specs/ecosystem/wave3-simplified-hybrid-delivery-and-agent-ops.spec.md` y codificado el grafo acíclico de ejecución Ola 3 en `midocker` (`0.2.0-1`), `mcp-proxmox-rest` (`v2.2.0`, `29` tools, ADR-0009) + `mcp-proxmox-lab` (`v1.1.0`, `7/7` PASS), `ops-11x` (`v2.0.0`, `9` tools MCP, `verify-deploy`, GitHub Actions CD, GitLab CI standalone, OpenTofu solo nube, `contracts/v2.0.0-freeze.json`, ADR-0002) + `ops-11x-lab` (`v1.1.0`, `7/7` PASS) + espejos Launchpad `ops-11x-{target,runner}-host` (`2.0.0-1`) y paridad `myapt` (`v0.1.0`, PPA `ppa:sinfallas/stuff`).
  - Documentados la matriz de propiedad sin solapamientos y aislamiento MIT/GPL-2.0/GPL-3.0 (`REQ-ECO-008`), registro explícito de deprecación para `precicd` (`inicio -i instalar`) y `cicd` (`deploy`/`rundeploy`) (`REQ-ECO-009`), checklist de toolchain para agentes IA (`mygit`, `gh`, `glab`, `tofu`, MCPs activos, `QA-GIT-GATE-01`, Safe Mode v2) (`REQ-ECO-010`) y bootstrap APT DEB822 nativo en reemplazo de `software-properties-common` (`REQ-ECO-011`).
  - Depositada la propuesta consolidada EN/ES `SEC-06` en `docs-11x/propuestas/2026-12-24-ops-11x-wave3-simplified-stack.md` deteniéndose estrictamente en commits locales certificados (`QA-GIT-GATE-01`).

## [1.0.0] - 2026-12-23

### Añadido
- **Inicialización del Plano de Control Global (`tecno-consultores/ops-11x-ecosystem`):** Establecido el plano de control `DOCS_ONLY` multi-repo para los `13` repositorios de la familia Ops-11X (`ops-11x`, `HostGrid`, `mcp-proxmox-rest`, `mcp-mikrotik-rest`, `mcp-nginx-proxy-manager`, `mygit`, `5` laboratorios Ground-Truth, `ops-11x-website` y este plano de control) con paridad 1:1 respecto a `tecno-consultores/qa-11x-ecosystem` (`AGENTS.md`, `ROADMAP.{md,es.md}`, `CONTRACTS.{md,es.md}`, `docs/specs/ecosystem/`, `llms.txt <= 4 KB`, `tests/test_control_plane.unit.py`, laboratorio embebido `QA-LAB-11X-STD` de `4` escenarios y CI de solo lectura en GitHub Actions).
- **Ola Graduada Wave 0–1 (Endurecimiento Consensuado Ola 0 y 5 Laboratorios Ground-Truth):**
  - Cerrados los `34` hallazgos consensuados (`CONS-01..CONS-34`) en `ops-11x` (`v1.1.2`), `HostGrid` (`v0.3.2`), `mcp-proxmox-rest` (`v1.2.1`), `mcp-mikrotik-rest` (`v2.0.1`) y `mygit` (`v2.5.2`, promovido a tier `enterprise`).
  - Publicados `5` laboratorios Ground-Truth independientes `QA-LAB-11X-STD` (`v1.0.0`, `32/32` escenarios PASS offline bajo Regla Cero): `ops-11x-lab` (`6/6`), `hostgrid-lab` (`7/7`), `mcp-proxmox-lab` (`6/6`), `mcp-mikrotik-lab` (`7/7`) y `mygit-lab` (`6/6`).

### Corregido
- **Estabilización de CI, Releases y Launchpad del Ecosistema (`G1–G5`):**
  - `ops-11x` (`c88ce36`): restaurada la sección `## [Unreleased]` en `CHANGELOG.{md,es.md}` (`QA-11X Enterprise CI` en verde).
  - `mcp-mikrotik-rest` (`7e32358`): fijados `playwright-core@1.65.2` + `@axe-core/playwright@4.14.1` en `devDependencies`, alineado `Dockerfile.qa` a `mcr.microsoft.com/playwright:v1.65.2-noble` y migrado `qa-pack` a `pnpm pack` (`QA-11X Enterprise PR Gate` en verde).
  - `HostGrid` (`2764d9e` + `5ef1d44` **`v0.3.2`**): montado `-v "$TMP_DIR:$TMP_DIR"` en `scripts/integration-e2e.sh`, cableada `HOSTGRID_AUDIT_HMAC_KEY` en `deploy/docker-compose.integration.yml`, publicado el **GitHub Release `v0.3.2`** (`17` artefactos: binarios estáticos, `.deb`/`.rpm`, SBOM CycloneDX 1.5 y `SHA256SUMS`) e imágenes multi-arquitectura `0.3.2` + `latest` en Docker Hub (`0 HIGH/CRITICAL` en Trivy).
  - `mygit` (`0798c96` + Launchpad `f1491fa`): construidos dinámicamente los fixtures sintéticos de secretos, añadido `--no-cov` en `make qa-integration` (`mutmut MSI = 90.49%`, `QA-11X Enterprise PR Gate` en verde) y sincronizado `2.5.2-1` en el PPA de Launchpad `ppa:sinfallas/stuff`.
