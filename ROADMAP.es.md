<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Hoja de Ruta Viva del Ecosistema (`ROADMAP.es.md`) — `ops-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](ROADMAP.md) · **Español (Espejo 1:1)**

**Alcance:** Cola global acíclica de coordinación para los `13` repositorios de la familia Ops-11X de Infraestructura Soberana y Tooling (`Ola 0` de endurecimiento, `5/5` laboratorios Ground-Truth, estabilización CI, release `HostGrid v0.3.2` y sincronización Launchpad `mygit 2.5.2-1` graduados a [CHANGELOG.es.md](CHANGELOG.es.md)).  
**Ola Activa:** `Wave 2` (`Hito 2 / v1.1.0` — 6.º laboratorio Ground-Truth, guardia de paridad pre-release y simulacro E2E offline de federación)  
**Siguiente Paso en Cola:** **Paso 5 (`2.1`) — Laboratorio Ground-Truth `mcp-nginx-proxy-manager-lab` (`v1.0.0`)**  
**Registro de Contratos:** [CONTRACTS.es.md](CONTRACTS.es.md) · **Historial Global:** [CHANGELOG.es.md](CHANGELOG.es.md) · **Specs Multi-Repo:** [docs/specs/ecosystem/README.es.md](docs/specs/ecosystem/README.es.md)

> **POLÍTICA DE HOJA DE RUTA VIVA (Patrón A — Estándar QA-11X):**
> 1. Este archivo rastrea **solo olas activas (`🚧 En Progreso`) y planificadas (`⏳ Pendiente`)**. Las tareas granulares permanecen dentro del `ROADMAP.{md,es.md}` de cada repositorio.
> 2. Al alcanzar el `100%`, se resume el cierre de la ola en [CHANGELOG.es.md](CHANGELOG.es.md) (y `CHANGELOG.md`) y se gradúa fuera de `ROADMAP.{md,es.md}`.
> 3. **Historial Entregado (`Wave 0–1`: Endurecimiento Ola 0 `CONS-01..34`, `5/5` laboratorios Ground-Truth `32/32` PASS, estabilización CI en todos los repos, GitHub Release `HostGrid v0.3.2` + Docker Hub multi-arch, sincronización Launchpad `mygit 2.5.2-1`):** Preservado permanentemente en [CHANGELOG.es.md](CHANGELOG.es.md).

---

## 🧭 Resumen de Estado Actual

| Dimensión | Estado Actual |
| :--- | :--- |
| **Ola Activa** | `Wave 2` (`Hito 2 / v1.1.0`) — `1/4` pasos completados (inicialización del plano de control `ops-11x-ecosystem`); `3` pasos planificados. |
| **Progreso General** | `Wave 0–1` (`Ola 0` + `5` Labs + Estabilización CI/Releases) **`100%` Certificado y Graduado** a [CHANGELOG.es.md](CHANGELOG.es.md); `Wave 2` al **`25%`** (`1/4` pasos). |
| **Siguiente Paso Recomendado** | Autorar y certificar el **Paso 5 (`2.1`)**: repositorio dedicado `tecno-consultores/mcp-nginx-proxy-manager-lab` (`v1.0.0`, `QA-LAB-11X-STD`, `6+` escenarios offline) para llevar la cobertura de laboratorios Ground-Truth a `6/6` productos operativos. |
| **Artefactos Publicados en Vivo** | `ops-11x v1.1.2` (PyPI + npmjs + MCP Registry + Docker Hub `base-ops-11x:1.1.2` + Launchpad `1.1.0-1`), `HostGrid v0.3.2` (GitHub Release `17` artefactos + Docker Hub multi-arch `server/web/relay:0.3.2`), `mcp-proxmox-rest v1.2.1` (npmjs + MCP Registry), `mcp-mikrotik-rest v2.0.1` (npmjs + MCP Registry), `mcp-nginx-proxy-manager v1.0.0` (npmjs + MCP Registry), `mygit v2.5.2` (PyPI + GitHub Release + Launchpad `2.5.2-1`), `5/5` `*-lab v1.0.0`, `ops-11x-website v1.1.0`. |

---

## 📊 Olas Activas y Planificadas del Ecosistema

| Hito | Nombre de la Ola | Prioridad y Dependencias Multi-Repo | Estado | Progreso |
| :--- | :--- | :--- | :---: | :---: |
| **Hito 2** | Wave 2 (`v1.1.0`) — 6.º Lab Ground-Truth (`NPM MCP`), Guardia de Paridad Pre-Release y E2E Offline de Federación | P1 · Depende de Wave 0–1 (graduada) | 🚧 En Progreso | 25% |
| **Hito 3** | Wave 3 (`v1.2.0`) — Rotación Unificada de Digests `ops-11x`, Refresco de Payload Runner y Observatorio Multi-Repo | P2 · Depende del Hito 2 | ⏳ Pendiente | 0% |

---

## 🚧 Hito 2: Wave 2 (`v1.1.0`) — Cobertura Total de Labs y Paridad de Releases

**Prioridad:** P1 | **Pasos:** `5–8` (`1/4` completado) | **Depende de:** Wave 0–1 (graduada).  
**Criterios Verificables de Salida:** Los `6/6` productos operativos cuentan con laboratorio Ground-Truth independiente `QA-LAB-11X-STD` (`--network none`, `--json <= 2 KB`, `0` ANSI, Zero-Footprint); los cheques pre-release verifican `## [Unreleased]`, escaneo completo de secretos rastreados y alineación de lockfiles/imágenes base; el E2E offline certifica `mcp-proxmox-rest` → `HostGrid` → `ops-11x` SARIF 2.1.0 de extremo a extremo sin credenciales reales.

- [x] **Paso 5a (`2.0`) — Inicializar Plano de Control Global `ops-11x-ecosystem` (`tecno-consultores/ops-11x-ecosystem` `v1.0.0`):** Creados `AGENTS.md`, `ROADMAP.{md,es.md}`, `CONTRACTS.{md,es.md}`, `CHANGELOG.{md,es.md}`, índice de specs EARS multi-repo, suite offline unitaria/lab Regla Cero y CI de solo lectura en GitHub Actions.
- [ ] **Paso 5b (`2.1`) — Laboratorio Ground-Truth `mcp-nginx-proxy-manager-lab` (`tecno-consultores/mcp-nginx-proxy-manager-lab` `v1.0.0`):** Entregar `6+` escenarios offline trimodales/adversariales (Virgin, Nominal, trampa SSRF/DNS-pinning, rollback Safe Mode, RBAC/JWT y neutralización `SEC-17`) con paridad 1:1 respecto a `mcp-mikrotik-lab` y `mcp-proxmox-lab`.
- [ ] **Paso 6 (`2.2`) — Guardia Anti-Regresión Pre-Release (`ops-11x-ecosystem` + `6` productos):** Codificar verificaciones deterministas pre-release que impidan perder `## [Unreleased]`, regresiones en escaneo de secretos sobre checkouts limpios, montajes `/tmp` faltantes en E2E y digests obsoletos de `base-node-ionic`/`base-python-uv` en CI y espejos Launchpad `bzr/*`.
- [ ] **Paso 7 (`2.3`) — E2E Encadenado Offline de Federación (`mcp-proxmox-rest` → `HostGrid` → `ops-11x`):** Certificar un fixture E2E offline orquestado desde host validando la ingesta del Federation Bundle v1 de Proxmox (`.federation.json` + `.sha256`) en HostGrid y el consumo de SARIF 2.1.0 de HostGrid en `ops-11x` con `0` credenciales vivas y `0` acoplamiento de código entre fronteras MIT/GPL.

---

## ⏳ Hito 3: Wave 3 (`v1.2.0`) — Rotación de Digests y Refresco de Payloads

**Prioridad:** P2 | **Pasos:** `9–10` (`0/2` completados) | **Depende de:** Hito 2.  
**Criterios Verificables de Salida:** El payload Launchpad `.deb` de `ops-11x-runner-host` rota `config.toml.template` a `sinfallas/base-ops-11x:1.1.2` (`sha256:ff909ad9...`); los `13` repositorios sincronizan digests fijados `sinfallas/*` vía `qa-11x-fleet-sync`; `ops-11x-website` y `docs-11x` reflejan la matriz completa de 13 repositorios.

- [ ] **Paso 9 (`3.1`) — Refrescar Payload Launchpad `ops-11x-runner-host` (`1.1.2-1`):** Actualizar `packaging/deb-payloads/ops-11x-runner-host/` (digest de `config.toml.template` + `MANIFEST.json`) y sincronizar con `bzr/ops-11x-runner-host` en el próximo release de payloads de `ops-11x`.
- [ ] **Paso 10 (`3.2`) — Sincronización Coordinada de Imágenes Base y Paridad en Portales:** Ejecutar verificación `qa-11x-fleet-sync` en los `13` repositorios Ops-11X, reconciliar scripts `@sinfallas/mcp-qa-11x` donde corresponda y reflejar métricas vivas en `ops-11x-website` y `docs-11x` (vía `propuestas/`).
