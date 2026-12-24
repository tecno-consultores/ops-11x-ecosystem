<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Hoja de Ruta Viva del Ecosistema (`ROADMAP.es.md`) — `ops-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](ROADMAP.md) · **Español (Espejo 1:1)**

**Alcance:** Cola global acíclica de coordinación para la familia Ops-11X de Infraestructura Soberana y Tooling (`Wave 0–1`: endurecimiento Ola 0, `5/5` laboratorios Ground-Truth, estabilización CI, release `HostGrid v0.3.2` y sincronización Launchpad `mygit 2.5.2-1` graduados a [CHANGELOG.es.md](CHANGELOG.es.md)).  
**Olas Activas:** `Wave 3` (`Hito 3 / v2.0.0` — Stack Híbrido Simplificado y Despliegue E2E por Agentes IA, `5/6` pasos certificados localmente a la espera de autorización de publicación) y `Wave 2` (`Hito 2 / v1.1.0` — 6.º laboratorio Ground-Truth y E2E encadenado de federación)  
**Siguiente Paso en Cola:** **Puerta de autorización humana para push/publicación de Wave 3 (`QA-GIT-GATE-01`)**, luego **Paso 5b (`2.1`) — `mcp-nginx-proxy-manager-lab` (`v1.0.0`)**  
**Registro de Contratos:** [CONTRACTS.es.md](CONTRACTS.es.md) · **Historial Global:** [CHANGELOG.es.md](CHANGELOG.es.md) · **Specs Multi-Repo:** [docs/specs/ecosystem/README.es.md](docs/specs/ecosystem/README.es.md)

> **POLÍTICA DE HOJA DE RUTA VIVA (Patrón A — Estándar QA-11X):**
> 1. Este archivo rastrea **solo olas activas (`🚧 En Progreso`) y planificadas (`⏳ Pendiente`)**. Las tareas granulares permanecen dentro del `ROADMAP.{md,es.md}` de cada repositorio.
> 2. Al alcanzar publicación final y cierre completo, se resume la ola en [CHANGELOG.es.md](CHANGELOG.es.md) (y `CHANGELOG.md`) y se gradúa fuera de `ROADMAP.{md,es.md}`.

---

## 🧭 Resumen de Estado Actual

| Dimensión | Estado Actual |
| :--- | :--- |
| **Ola Activa (Prioritaria)** | `Wave 3` (`Hito 3 / v2.0.0`, `SPEC-OPS-ECOSYSTEM-WAVE3`) — `5/6` pasos acíclicos certificados localmente (`midocker 0.2.0-1`, `mcp-proxmox-rest v2.2.0` + `mcp-proxmox-lab 7/7`, `ops-11x v2.0.0` + `ops-11x-lab 7/7` + `.deb` Launchpad `2.0.0-1`, paridad `myapt v0.1.0` en PPA, `ops-11x-ecosystem` y propuesta `docs-11x`); pendiente de autorización humana `QA-GIT-GATE-01` para push/publicación remota. |
| **Ola Paralela** | `Wave 2` (`Hito 2 / v1.1.0`) — `1/4` pasos completados; `3` pasos planificados (`mcp-nginx-proxy-manager-lab`, guardia de paridad pre-release, E2E offline encadenado de federación). |
| **Artefactos Locales Verificados (Ola 3)** | `midocker 0.2.0-1` (espejo Launchpad), `mcp-proxmox-rest v2.2.0` (`29` tools, `proxmox_provision_guest`), `mcp-proxmox-lab v1.1.0` (`7/7` PASS), `ops-11x v2.0.0` (`9` tools, `verify-deploy`, OpenTofu solo nube, cero Ansible, GitHub Actions CD, GitLab CI standalone, `base-ops-11x:2.0.0`), `ops-11x-lab v1.1.0` (`7/7` PASS), `ops-11x-{target,runner}-host 2.0.0-1` (espejos Launchpad), `myapt v0.1.0` (`ppa:sinfallas/stuff`). |

---

## 📊 Olas Activas y Planificadas del Ecosistema

| Hito | Nombre de la Ola | Prioridad y Dependencias Multi-Repo | Estado | Progreso |
| :--- | :--- | :--- | :---: | :---: |
| **Hito 3** | Wave 3 (`v2.0.0`) — Stack Híbrido Simplificado y Despliegue E2E por Agentes IA (`REQ-ECO-007..012`) | P0 · Grafo acíclico: `midocker` → `mcp-proxmox-rest` → `ops-11x` + espejos → paridad `myapt` → `ops-11x-ecosystem` y `docs-11x` | 🚧 En Progreso | 83% |
| **Hito 2** | Wave 2 (`v1.1.0`) — 6.º Lab Ground-Truth (`NPM MCP`), Guardia de Paridad Pre-Release y E2E Offline de Federación | P1 · Depende de Wave 0–1 (graduada) | 🚧 En Progreso | 25% |

---

## 🚧 Hito 3: Wave 3 (`v2.0.0`) — Stack Híbrido Simplificado (`REQ-ECO-007`)

**Prioridad:** P0 | **Pasos:** `1–6` (`5/6` certificados localmente) | **Spec:** [`SPEC-OPS-ECOSYSTEM-WAVE3`](docs/specs/ecosystem/wave3-simplified-hybrid-delivery-and-agent-ops.spec.md).  
**Orden Acíclico de Dependencias:** `1. midocker` → `2. mcp-proxmox-rest v2.2.0` → `3. ops-11x v2.0.0` + espejos → `4. paridad myapt Launchpad` → `5. ops-11x-ecosystem y propuesta docs-11x` → `6. Puerta de publicación/push autorizada por operador`.

- [x] **Paso 1 (`3.1`) — `midocker` (`0.2.0-1`, `SPEC-MIDOCKER-11X`):** Mantenidos `docker-model-plugin`, `cagent` y `docker-sbx` en `Depends:`; desacoplado `Pre-Depends:` de `precicd`; endurecido `debian/postinst`; migrado a `debhelper-compat (= 13)`, `Standards-Version: 4.7.0` y `Rules-Requires-Root: no` (`0` warnings/errores en `lintian` offline).
- [x] **Paso 2 (`3.2`) — `mcp-proxmox-rest` (`v2.2.0`) + `mcp-proxmox-lab` (`v1.1.0`, `SPEC-V220-CURATED-GUEST-PROVISIONING`):** Añadida `proxmox_provision_guest` (`29` tools, solo `PVEAPIToken`, plantillas/imágenes oficiales Ubuntu 26.04, Safe Mode v2 + `PlanStore`, entrega detenida Docker-LXC con `manual_next_step`, `pbs_backup_coverage`, ADR-0009, `80.66%` MSI Stryker y `7/7` lab offline PASS).
- [x] **Paso 3 (`3.3`) — `ops-11x` (`v2.0.0`) + `ops-11x-lab` (`v1.1.0`) + Espejos Launchpad (`2.0.0-1`, `SPEC-V200-SIMPLIFIED-HYBRID-STACK`):** Retirados Ansible/Semaphore y `bpg/proxmox`; mantenido OpenTofu solo para AWS/Azure con `cloud-init` DEB822 nativo; aligerado `base-ops-11x:2.0.0` (`13` binarios); ampliados `ops-11x-{target,runner}-host` (`2.0.0-1`, 1-LXC LAN Runner Hub, `glrt-*`); añadidos workflows GitHub Actions CD, GitLab CI standalone, `ops-11x verify-deploy`, `verify_live_deployment` (`9` tools MCP), `contracts/v2.0.0-freeze.json`, ADR-0002 y `7/7` lab offline PASS.
- [x] **Paso 4 (`3.4`) — Paridad Launchpad PPA de `myapt` (`v0.1.0`):** Reflejado el bootstrap DEB822 nativo de `ppa:sinfallas/stuff` (`0.1.0-1`) en `README`, `CONTRACTS`, `ROADMAP` y plantillas cloud-init (cero `software-properties-common` / `add-apt-repository`).
- [x] **Paso 5 (`3.5`) — Gobernanza Ola 3 en `ops-11x-ecosystem` y Propuesta `docs-11x`:** Actualizados los `8/8` pares EN/ES, matrices de propiedad y deprecación, checklist de toolchain para agentes IA (`mygit`, `gh`, `glab`, `tofu`, MCPs activos) y depositada propuesta consolidada EN/ES `SEC-06` en `docs-11x/propuestas/`.
- [ ] **Paso 6 (`3.6`) — Puerta de Publicación y Distribución Autorizada por Humano (`QA-GIT-GATE-01`):** A la espera de autorización explícita del operador para empujar commits locales certificados, publicar tags `v2.2.0` / `v2.0.0` en GitHub/PyPI/npmjs/Docker Hub/MCP Registry, subir paquetes `0.2.0-1` y `2.0.0-1` al PPA Launchpad y aplicar la propuesta en `docs-11x`.

---

## 🚧 Hito 2: Wave 2 (`v1.1.0`) — Cobertura Total de Labs y Paridad de Releases

**Prioridad:** P1 | **Pasos:** `5–8` (`1/4` completado) | **Depende de:** Wave 0–1 (graduada).  
**Criterios Verificables de Salida:** Los `6/6` productos operativos cuentan con laboratorio Ground-Truth independiente `QA-LAB-11X-STD` (`--network none`, `--json <= 2 KB`, `0` ANSI, Zero-Footprint); los cheques pre-release refuerzan `G1–G5`; el E2E offline certifica `mcp-proxmox-rest` → `HostGrid` → `ops-11x` SARIF 2.1.0 sin credenciales reales.

- [x] **Paso 5a (`2.0`) — Inicializar Plano de Control Global `ops-11x-ecosystem` (`v1.0.0`):** Establecidos gobernanza bilingüe, índice de specs EARS multi-repo, suite offline unitaria/lab Regla Cero y CI de solo lectura en GitHub Actions.
- [ ] **Paso 5b (`2.1`) — Laboratorio Ground-Truth `mcp-nginx-proxy-manager-lab` (`v1.0.0`):** Entregar `6+` escenarios offline adversariales (Virgin, Nominal, trampa SSRF/DNS-pinning, rollback Safe Mode, RBAC/JWT y neutralización `SEC-17`).
- [ ] **Paso 6 (`2.2`) — Guardia Anti-Regresión Pre-Release:** Codificar verificaciones deterministas pre-release (`G1–G5`) en workflows CI y espejos Launchpad `bzr/*`.
- [ ] **Paso 7 (`2.3`) — E2E Encadenado Offline de Federación (`mcp-proxmox-rest` → `HostGrid` → `ops-11x`):** Certificar la ingesta del Federation Bundle v1 de Proxmox en HostGrid y el consumo de SARIF 2.1.0 de HostGrid en `ops-11x` con `0` acoplamiento de código entre licencias.

---

## 🗑️ Registro de Deprecación de Paquetes Heredados (`REQ-ECO-009`)

| Paquete / Mecanismo Heredado | Estado | Reemplazado Por (Canónico Ola 3) |
| :--- | :---: | :--- |
| **`precicd` (`inicio -i instalar`)** | **Deprecado** *(nuevos despliegues Ops-11X)* | Bootstrap DEB822 nativo → `myapt` + `midocker` + `ops-11x-target-host` / `ops-11x-runner-host` |
| **`cicd` (`deploy` / `rundeploy` / `expect`)** | **Deprecado** *(nuevos despliegues Ops-11X)* | `ops-11x` GitLab CI (`standalone`/`include`) y GitHub Actions CD → `ops-11x-deploy-gate` (SSH `ForceCommand`) |
| **Ansible / Semaphore (`blueprints/ansible-semaphore/`, `bpg/proxmox`)** | **Retirado (`ops-11x v2.0.0`)** | `mcp-proxmox-rest v2.2.0` (Proxmox) + OpenTofu solo AWS/Azure + roles `.deb` (`ops-11x-target-host`, `ops-11x-runner-host`) |
| **`software-properties-common` / `add-apt-repository`** | **Retirado (Ola 3)** | APT DEB822 nativo (`/etc/apt/sources.list.d/sinfallas-stuff.sources` + `/etc/apt/keyrings/sinfallas-stuff.asc`) + `myapt` |
