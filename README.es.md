<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗼 `ops-11x-ecosystem` — Plano de Control Global

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](README.md) · **Español (Espejo 1:1)**

[![License: MIT](https://img.shields.io/badge/License-MIT-46b074.svg)](LICENSE)
[![Tier: Enterprise](https://img.shields.io/badge/QA--11X-Enterprise-22d3ee.svg)](.qa-11x.json)
[![Local Sovereignty](https://img.shields.io/badge/Policy-QA--GIT--GATE--01-0ea5e9.svg)](SECURITY.es.md)

**Plano de control global de gobernanza, hoja de ruta acíclica por olas, registro de contratos compartidos, política de aislamiento de licencias MIT/GPL, índice de especificaciones EARS multi-repo y registro global de cambios para la familia Ops-11X de Infraestructura Soberana y Tooling (Ola 3 — Stack Híbrido Simplificado).**

> **¿Buscas documentación para usuarios finales o guías de instalación?** Visita la **Documentación Técnica Unificada 11X** en **[`docs-11x.tecnoconsultores.net/es/`](https://docs-11x.tecnoconsultores.net/es/ops-11x/)** (`tecno-consultores/docs-11x`) y el portal de producto en **[`ops-11x.tecnoconsultores.net`](https://ops-11x.tecnoconsultores.net/)** (`tecno-consultores/ops-11x-website`). Este repositorio es el **plano de control de gobernanza y ejecución** para mantenedores y agentes IA — contiene cero código de aplicación y nunca duplica listas de tareas internas por repositorio.

---

## 🗺️ Mapa Oficial de Repositorios y Paquetes del Ecosistema

| Rol | Repositorio / Paquete | Licencia | Versión Actual | Canal(es) de Distribución |
| :--- | :--- | :---: | :---: | :--- |
| **Plano de Control** | [`tecno-consultores/ops-11x-ecosystem`](https://github.com/tecno-consultores/ops-11x-ecosystem) | `MIT` | `v2.2.0` | Git (gobernanza `DOCS_ONLY`, guardia `G1-G5`, E2E Federación Encadenada) |
| **Motor Core** | [`tecno-consultores/ops-11x`](https://github.com/tecno-consultores/ops-11x) | `MIT` | `v2.1.2` | PyPI (`ops-11x`), npmjs (`@sinfallas/mcp-ops-11x`, `9` tools) + MCP Registry, Docker Hub multi-arch (`sinfallas/base-ops-11x:2.1.1`, `13` tools, sin Ansible), Launchpad PPA (`ops-11x-{target,runner}-host` `2.1.2-1`) |
| **CLI APT Día 0/1** | [`tecno-consultores/myapt`](https://github.com/tecno-consultores/myapt) | `MIT` | `v0.2.2` | GitHub Releases, Launchpad PPA (`ppa:sinfallas/stuff`, `myapt` `0.2.2-1`, DEB822 nativo, cero `software-properties-common`) |
| **Rol Docker `.deb`** | `midocker` (Launchpad PPA) | `GPL-2.0-only` | `0.2.2-1` | Launchpad PPA (`ppa:sinfallas/stuff`, `debhelper-compat (= 13)`, rotación de logs `daemon.json`, usuarios humanos UID `>= 1000` en grupo `docker`) |
| **Plano Día 2** | [`tecno-consultores/HostGrid`](https://github.com/tecno-consultores/HostGrid) | `GPL-3.0-only` | `v0.3.3` | GitHub Releases (binarios Go estáticos, SBOM CycloneDX), Docker Hub multi-arch (`sinfallas/hostgrid-{server,web,relay}`), Launchpad PPA (`hostgrid-{agent,relay}` `0.3.3-1`) |
| **MCP Hipervisor** | [`tecno-consultores/mcp-proxmox-rest`](https://github.com/tecno-consultores/mcp-proxmox-rest) | `MIT` | `v3.2.0` | npmjs (`@sinfallas/mcp-proxmox-rest`, `30` tools incl. federación PDM 1.0 GA, `proxmox_provision_guest` y `proxmox_export_guest_blueprint` ADR-0010) + MCP Registry |
| **MCP Red** | [`tecno-consultores/mcp-mikrotik-rest`](https://github.com/tecno-consultores/mcp-mikrotik-rest) | `MIT` | `v3.1.1` | npmjs (`@sinfallas/mcp-mikrotik-rest`, `30` tools incl. singletons RouterOS v7, allowlist `on-link`, diagnóstico elicitation y `mikrotik_plan_maintenance_waves`) + MCP Registry |
| **MCP Proxy Borde** | [`tecno-consultores/mcp-nginx-proxy-manager`](https://github.com/tecno-consultores/mcp-nginx-proxy-manager) | `MIT` | `v1.3.0` | npmjs (`@sinfallas/mcp-nginx-proxy-manager`, `40` tools incl. `npm_batch_fleet_audit`, OIDC JWKS) + MCP Registry |
| **MCP Registro** | [`tecno-consultores/mcp-dockerhub-rest`](https://github.com/tecno-consultores/mcp-dockerhub-rest) | `MIT` | `v1.3.0` | npmjs (`@sinfallas/mcp-dockerhub-rest`, `37` tools incl. `hub_diff_sbom_attestations` y OCI v1.1 opt-in) + MCP Registry |
| **Peer GitOps** | [`sinfallas/mygit`](https://github.com/sinfallas/mygit) | `GPL-2.0-only` | `v2.6.1` | PyPI (`mygit-cli`), GitHub Releases, Launchpad PPA (`ppa:sinfallas/stuff`, `2.6.1-1`) |
| **Lab Ground-Truth** | [`tecno-consultores/ops-11x-lab`](https://github.com/tecno-consultores/ops-11x-lab) | `MIT` | `v1.2.1` | Clon Git local + Docker Regla Cero (`8/8` escenarios) |
| **Lab Ground-Truth** | [`tecno-consultores/myapt-lab`](https://github.com/tecno-consultores/myapt-lab) | `MIT` | `v0.2.2` | Clon Git local + Docker Regla Cero (`35/35` escenarios) |
| **Lab Ground-Truth** | [`tecno-consultores/hostgrid-lab`](https://github.com/tecno-consultores/hostgrid-lab) | `GPL-3.0-only` | `v1.1.0` | Clon Git local + Docker Regla Cero (`7/7` escenarios) |
| **Lab Ground-Truth** | [`tecno-consultores/mcp-proxmox-lab`](https://github.com/tecno-consultores/mcp-proxmox-lab) | `MIT` | `v1.5.0` | Clon Git local + Docker Regla Cero (`9/9` escenarios + `live` opt-in) |
| **Lab Ground-Truth** | [`tecno-consultores/mcp-mikrotik-lab`](https://github.com/tecno-consultores/mcp-mikrotik-lab) | `MIT` | `v1.2.1` | Clon Git local + Docker Regla Cero (`7/7` escenarios) |
| **Lab Ground-Truth** | [`tecno-consultores/mcp-nginx-proxy-manager-lab`](https://github.com/tecno-consultores/mcp-nginx-proxy-manager-lab) | `MIT` | `v1.0.0` | Clon Git local + Docker Regla Cero (`6/6` escenarios) |
| **Lab Ground-Truth** | [`tecno-consultores/mcp-dockerhub-lab`](https://github.com/tecno-consultores/mcp-dockerhub-lab) | `MIT` | `v1.2.0` | Clon Git local + Docker Regla Cero (`7/7` escenarios) |
| **Lab Ground-Truth** | [`sinfallas/mygit-lab`](https://github.com/sinfallas/mygit-lab) | `GPL-2.0-only` | `v1.1.0` | Clon Git local + Docker Regla Cero (`6/6` escenarios) |
| **Portal Público** | [`tecno-consultores/ops-11x-website`](https://github.com/tecno-consultores/ops-11x-website) | `MIT` | `v1.1.0` | Cloudflare Pages (`https://ops-11x.tecnoconsultores.net/`) |

> **Línea Base de Laboratorios Ground-Truth (`QA-LAB-11X-STD`):** `8/8` laboratorios offline independientes · **`85/85` escenarios offline PASS** bajo Docker Regla Cero no-root serializado (`--network none`).

---

## 🚀 Bootstrap Día-0 en Hosts Ubuntu (DEB822 Nativo — `REQ-ECO-011`)

Los hosts Ubuntu `24.04` (`noble`) y `26.04` (`resolute`) configuran `ppa:sinfallas/stuff` mediante APT DEB822 nativo y un keyring aislado — sin instalar el obsoleto `software-properties-common` ni `add-apt-repository`:

```bash
sudo install -d -m 0755 /etc/apt/keyrings
curl -fsSL "https://keyserver.ubuntu.com/pks/lookup?op=get&search=0x6CBDF4AC1D98F36A67068B77AF4A89A7FBBEBFF2" | sudo tee /etc/apt/keyrings/sinfallas-stuff.asc >/dev/null
printf 'Types: deb\nURIs: https://ppa.launchpadcontent.net/sinfallas/stuff/ubuntu\nSuites: %s\nComponents: main\nSigned-By: /etc/apt/keyrings/sinfallas-stuff.asc\n' "$(. /etc/os-release && printf '%s' "${VERSION_CODENAME}")" | sudo tee /etc/apt/sources.list.d/sinfallas-stuff.sources >/dev/null
sudo apt-get update && sudo apt-get install -y myapt
```

Una vez instalado `myapt`, aprovisiona hosts destino con `myapt install midocker ops-11x-target-host` o hubs aislados LAN Runner Hub con `myapt install midocker ops-11x-runner-host`.

---

## 🧭 Documentos del Plano de Control

- **[`ROADMAP.es.md`](ROADMAP.es.md):** Olas activas y planificadas del ecosistema (incluyendo grafo de dependencias Ola 3), deprecaciones heredadas y criterios de salida.
- **[`CONTRACTS.es.md`](CONTRACTS.es.md):** Registro de contratos congelados (`v1.0.0`, `v1.1.0`, `v2.0.0`), matriz de propiedad sin solapamientos, registro de deprecaciones, canales de distribución y reglas de aislamiento MIT/GPL-3.0/GPL-2.0.
- **[`CHANGELOG.es.md`](CHANGELOG.es.md):** Registro global de cierres de olas e hitos de gobernanza de la familia.
- **[`docs/specs/ecosystem/README.es.md`](docs/specs/ecosystem/README.es.md):** Índice y política de autoría para especificaciones EARS (`REQ-NNN`) multi-repo.
- **[`AGENTS.md`](AGENTS.md):** Protocolo operativo obligatorio, checklist de herramientas del agente IA (`REQ-ECO-010`), checklist anti-regresión pre-release y vetos.
- **[`TESTING.es.md`](TESTING.es.md)** y **[`SECURITY.es.md`](SECURITY.es.md):** Validación offline en Docker y garantías de soberanía local (`OPS-RULE-ZERO`, `QA-GIT-GATE-01`, `SEC-06`).
- **[`CONTRIBUTING.es.md`](CONTRIBUTING.es.md)** y **[`CODE_OF_CONDUCT.es.md`](CODE_OF_CONDUCT.es.md):** Guía de contribución humana/IA y estándares de comunidad.

---

## 🛡️ Invariantes No Negociables del Ecosistema

- **Soberanía Local (`QA-GIT-GATE-01`) y Cero Mutación Autónoma (`OPS-DEPLOY-GATE-01`):** Los agentes IA y servidores MCP nunca ejecutan `tofu apply`, despliegues SSH forced-command sin aprobación, parcheos no aprobados ni `git push` / publicaciones automáticas (requieren aprobación humana Safe Mode v2 en puertas de infraestructura).
- **Regla Cero y Cero `docker.sock` (`OPS-RULE-ZERO`):** Todo linter, suite de pruebas y laboratorio Ground-Truth corre en contenedores Docker efímeros no-root fijados por `@sha256:`, serializados de `1` en `1` (`QA_MAX_CONCURRENT_CONTAINERS=1`, `--network none` offline).
- **Aislamiento Estricto de Licencias:** Los paquetes `MIT` (`ops-11x`, `mcp-*`, `myapt`), `GPL-3.0-only` (`HostGrid`) y `GPL-2.0-only` (`mygit`, `midocker`) comparten cero código de runtime y se integran únicamente mediante contratos congelados JSON/SARIF/CLI.
- **Documentación Técnica Single-Writer (`docs-11x`):** Las sesiones hermanas nunca editan archivos rastreados dentro de `docs-11x`; las actualizaciones verificadas entran mediante propuestas Markdown bilingües libres de secretos en `docs-11x/propuestas/`.

---

## Licencia

Licencia MIT — Copyright (C) 2026 Jesus Palencia (Creado en Tecno Consultores). Ver [LICENSE](LICENSE).
