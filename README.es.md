<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗼 `ops-11x-ecosystem` — Plano de Control Global

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](README.md) · **Español (Espejo 1:1)**

[![License: MIT](https://img.shields.io/badge/License-MIT-46b074.svg)](LICENSE)
[![Tier: Enterprise](https://img.shields.io/badge/QA--11X-Enterprise-22d3ee.svg)](.qa-11x.json)
[![Local Sovereignty](https://img.shields.io/badge/Policy-QA--GIT--GATE--01-0ea5e9.svg)](SECURITY.es.md)

**Plano de control global de gobernanza, hoja de ruta acíclica por olas, registro de contratos compartidos, política de aislamiento de licencias MIT/GPL, índice de especificaciones EARS multi-repo y registro global de cambios para los `13` repositorios de la familia Ops-11X de Infraestructura Soberana y Tooling.**

> **¿Buscas documentación para usuarios finales o guías de instalación?** Visita la **Documentación Técnica Unificada 11X** en **[`docs-11x.tecnoconsultores.net/es/`](https://docs-11x.tecnoconsultores.net/es/ops-11x/)** (`tecno-consultores/docs-11x`) y el portal de producto en **[`ops-11x.tecnoconsultores.net`](https://ops-11x.tecnoconsultores.net/)** (`tecno-consultores/ops-11x-website`). Este repositorio es el **plano de control de gobernanza y ejecución** para mantenedores y agentes IA — contiene cero código de aplicación y nunca duplica listas de tareas internas por repositorio.

---

## 🗺️ Mapa Oficial de los 13 Repositorios del Ecosistema

| Rol | Repositorio | Licencia | Último Tag | Canal(es) de Distribución |
| :--- | :--- | :---: | :---: | :--- |
| **Plano de Control** | [`tecno-consultores/ops-11x-ecosystem`](https://github.com/tecno-consultores/ops-11x-ecosystem) | `MIT` | `v1.0.0` | Git (gobernanza `DOCS_ONLY`) |
| **Motor Core** | [`tecno-consultores/ops-11x`](https://github.com/tecno-consultores/ops-11x) | `MIT` | `v1.1.2` | PyPI (`ops-11x`), npmjs (`@sinfallas/mcp-ops-11x`) + MCP Registry, Docker Hub (`sinfallas/base-ops-11x`), Launchpad PPA (`1.1.0-1`) |
| **Plano Día 2** | [`tecno-consultores/HostGrid`](https://github.com/tecno-consultores/HostGrid) | `GPL-3.0-only` | `v0.3.2` | GitHub Releases (binarios Go estáticos, `.deb`/`.rpm`, SBOM CycloneDX), Docker Hub multi-arch (`sinfallas/hostgrid-{server,web,relay}`) |
| **MCP Hipervisor** | [`tecno-consultores/mcp-proxmox-rest`](https://github.com/tecno-consultores/mcp-proxmox-rest) | `MIT` | `v1.2.1` | npmjs (`@sinfallas/mcp-proxmox-rest`) + MCP Registry (`28` tools) |
| **MCP Red** | [`tecno-consultores/mcp-mikrotik-rest`](https://github.com/tecno-consultores/mcp-mikrotik-rest) | `MIT` | `v2.0.1` | npmjs (`@sinfallas/mcp-mikrotik-rest`) + MCP Registry (`29` tools) |
| **MCP Proxy Borde** | [`tecno-consultores/mcp-nginx-proxy-manager`](https://github.com/tecno-consultores/mcp-nginx-proxy-manager) | `MIT` | `v1.0.0` | npmjs (`@sinfallas/mcp-nginx-proxy-manager`) + MCP Registry (`39` tools) |
| **Peer GitOps** | [`sinfallas/mygit`](https://github.com/sinfallas/mygit) | `GPL-2.0-only` | `v2.5.2` | PyPI (`mygit-cli`), GitHub Releases, Launchpad PPA (`ppa:sinfallas/stuff`, `2.5.2-1`) |
| **Lab Ground-Truth** | [`tecno-consultores/ops-11x-lab`](https://github.com/tecno-consultores/ops-11x-lab) | `MIT` | `v1.0.0` | Clon Git local + Docker Regla Cero (`6/6` escenarios) |
| **Lab Ground-Truth** | [`tecno-consultores/hostgrid-lab`](https://github.com/tecno-consultores/hostgrid-lab) | `GPL-3.0-only` | `v1.0.0` | Clon Git local + Docker Regla Cero (`7/7` escenarios) |
| **Lab Ground-Truth** | [`tecno-consultores/mcp-proxmox-lab`](https://github.com/tecno-consultores/mcp-proxmox-lab) | `MIT` | `v1.0.0` | Clon Git local + Docker Regla Cero (`6/6` escenarios) |
| **Lab Ground-Truth** | [`tecno-consultores/mcp-mikrotik-lab`](https://github.com/tecno-consultores/mcp-mikrotik-lab) | `MIT` | `v1.0.0` | Clon Git local + Docker Regla Cero (`7/7` escenarios) |
| **Lab Ground-Truth** | [`sinfallas/mygit-lab`](https://github.com/sinfallas/mygit-lab) | `GPL-2.0-only` | `v1.0.0` | Clon Git local + Docker Regla Cero (`6/6` escenarios) |
| **Portal Público** | [`tecno-consultores/ops-11x-website`](https://github.com/tecno-consultores/ops-11x-website) | `MIT` | `v1.1.0` | Cloudflare Pages (`https://ops-11x.tecnoconsultores.net/`) |

---

## 🧭 Documentos del Plano de Control

- **[`ROADMAP.es.md`](ROADMAP.es.md):** Olas activas y planificadas del ecosistema, dependencias multi-repo y criterios de salida.
- **[`CONTRACTS.es.md`](CONTRACTS.es.md):** Registro de contratos congelados entre repositorios, canales de distribución y reglas de aislamiento MIT/GPL-3.0/GPL-2.0.
- **[`CHANGELOG.es.md`](CHANGELOG.es.md):** Registro global de cierres de olas e hitos de gobernanza de la familia.
- **[`docs/specs/ecosystem/README.es.md`](docs/specs/ecosystem/README.es.md):** Índice y política de autoría para especificaciones EARS (`REQ-NNN`) multi-repo.
- **[`AGENTS.md`](AGENTS.md):** Protocolo operativo obligatorio, checklist anti-regresión pre-release y vetos para agentes IA.
- **[`TESTING.es.md`](TESTING.es.md)** y **[`SECURITY.es.md`](SECURITY.es.md):** Validación offline en Docker y garantías de soberanía local (`OPS-RULE-ZERO`, `QA-GIT-GATE-01`, `SEC-06`).
- **[`CONTRIBUTING.es.md`](CONTRIBUTING.es.md)** y **[`CODE_OF_CONDUCT.es.md`](CODE_OF_CONDUCT.es.md):** Guía de contribución humana/IA y estándares de comunidad.

---

## 🛡️ Invariantes No Negociables del Ecosistema

- **Soberanía Local (`QA-GIT-GATE-01`) y Cero Mutación Autónoma (`OPS-DEPLOY-GATE-01`):** Los agentes IA y servidores MCP nunca ejecutan `ansible-playbook`, `tofu apply`, parcheos sin aprobación ni `git push` / publicaciones automáticas.
- **Regla Cero y Cero `docker.sock` (`OPS-RULE-ZERO`):** Todo linter, suite de pruebas y laboratorio Ground-Truth corre en contenedores Docker efímeros no-root fijados por `@sha256:`, serializados de `1` en `1` (`QA_MAX_CONCURRENT_CONTAINERS=1`, `--network none` offline).
- **Aislamiento Estricto de Licencias:** Los repositorios `MIT` (`ops-11x`, `mcp-*`), `GPL-3.0-only` (`HostGrid`) y `GPL-2.0-only` (`mygit`) comparten cero código de runtime y se integran únicamente mediante contratos congelados JSON/SARIF/CLI.
- **Documentación Técnica Single-Writer (`docs-11x`):** Las sesiones hermanas nunca editan archivos rastreados dentro de `docs-11x`; las actualizaciones verificadas entran mediante propuestas Markdown bilingües libres de secretos en `docs-11x/propuestas/`.

---

## Licencia

Licencia MIT — Copyright (C) 2026 Jesus Palencia (Creado en Tecno Consultores). Ver [LICENSE](LICENSE).
