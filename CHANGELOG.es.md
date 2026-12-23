<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 📜 Registro Global de Cambios del Ecosistema (`CHANGELOG.es.md`) — `ops-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](CHANGELOG.md) · **Español (Espejo 1:1)**

Todos los cierres de olas a nivel de familia, congelaciones de contratos multi-repo e hitos de gobernanza de la **Familia Ops-11X de Infraestructura Soberana y Tooling** se documentan aquí siguiendo [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y [Versionado Semántico](https://semver.org/lang/es/).

## [Unreleased]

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
