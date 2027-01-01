<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Hoja de Ruta Viva del Ecosistema (`ROADMAP.es.md`) — `ops-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](ROADMAP.md) · **Español (Espejo 1:1)**

**Alcance:** Cola global acíclica de coordinación para la familia Ops-11X de Infraestructura Soberana y Tooling (`Wave 0–3` — endurecimiento consensuado Ola 0, Stack Híbrido Simplificado `v2.0.0` / `v2.1.2`, `8/8` laboratorios Ground-Truth con `82/82` escenarios PASS offline incluyendo `mcp-nginx-proxy-manager-lab v1.0.0`, guardia determinista anti-regresión pre-release `G1–G5` + `LIC-ISO`, E2E encadenado offline de federación, `mcp-mikrotik-rest v3.1.0`, `mcp-nginx-proxy-manager v1.3.0`, `mcp-proxmox-rest v3.0.2`, `mcp-dockerhub-rest v1.2.1` y `myapt v0.2.2` — graduados a [CHANGELOG.es.md](CHANGELOG.es.md)).  
**Ola Activa:** `Wave 4` (`Hito 4 / v2.1.0` — Adopción de APIs GA Upstream y Cola de Mantenimiento del Ecosistema)  
**Siguiente Paso en Cola:** Monitorear hitos GA upstream (API estable de Proxmox Datacenter Manager, investigación v2 de organizaciones/webhooks de Docker Hub, esquemas OpenAPI NPM `v2.18+`) y mantener en verde `G1–G5` + E2E de federación en futuras entregas.  
**Registro de Contratos:** [CONTRACTS.es.md](CONTRACTS.es.md) · **Historial Global:** [CHANGELOG.es.md](CHANGELOG.es.md) · **Specs Multi-Repo:** [docs/specs/ecosystem/README.es.md](docs/specs/ecosystem/README.es.md)

> **POLÍTICA DE HOJA DE RUTA VIVA (Patrón A — Estándar QA-11X):**
> 1. Este archivo rastrea **solo olas activas (`🚧 En Progreso`) y planificadas (`⏳ Pendiente`)**. Las tareas granulares permanecen dentro del `ROADMAP.{md,es.md}` de cada repositorio.
> 2. Al alcanzar publicación final y cierre completo, se resume la ola en [CHANGELOG.es.md](CHANGELOG.es.md) (y `CHANGELOG.md`) y se gradúa fuera de `ROADMAP.{md,es.md}`.

---

## 🧭 Resumen de Estado Actual

| Dimensión | Estado Actual |
| :--- | :--- |
| **Línea Base Graduada (`v2.0.0`)** | Todos los hitos `Wave 0–3` publicados y certificados en `17` repositorios activos (`ops-11x v2.1.2`, `myapt v0.2.2`, `HostGrid v0.3.3`, `mcp-proxmox-rest v3.0.2`, `mcp-mikrotik-rest v3.1.0`, `mcp-nginx-proxy-manager v1.3.0`, `mcp-dockerhub-rest v1.2.1`, `mygit v2.5.3`, `midocker 0.2.0-1`, `8/8` laboratorios Ground-Truth con `82/82` PASS offline, `scripts/pre_release_guard.py` y `tests/test_federation_e2e.unit.py`). |
| **Ola Activa** | `Wave 4` (`Hito 4 / v2.1.0`) — capacidades condicionadas a lanzamientos GA upstream y endurecimiento continuo del ecosistema (`0%`, esperando APIs GA upstream). |
| **Invariantes Congelados de Ola 3 y 2** | `midocker 0.2.0-1`, bootstrap nativo DEB822 de `myapt` (`0` `software-properties-common`), `mcp-proxmox-rest` (`2.2.0` → `v3.0.2`), `ops-11x` (`2.0.0` → `v2.1.2`), guardia pre-release `G1–G5` y `0` acoplamiento de runtime entre licencias (`MIT` ↔ `GPL-3.0-only` ↔ `GPL-2.0-only`). |

---

## 📊 Olas Activas y Planificadas del Ecosistema

| Hito | Nombre de la Ola | Prioridad y Dependencias Multi-Repo | Estado | Progreso |
| :--- | :--- | :--- | :---: | :---: |
| **Hito 4** | Wave 4 (`v2.1.0`) — Integraciones GA Upstream y Endurecimiento Continuo del Ecosistema | P2 · Depende de Wave 2 y Wave 3 (`v2.0.0`, graduadas) y de APIs GA upstream | ⏳ Pendiente | 0% |

---

## ⏳ Hito 4: Wave 4 (`v2.1.0`) — Adopción GA Upstream y Cola de Mantenimiento

**Prioridad:** P2 | **Dependencias:** Wave 2 y Wave 3 (`v2.0.0`, graduadas).  
**Criterios Verificables de Salida:** Toda capacidad condicionada a upstream ingresa mediante especificación EARS (`REQ-NNN`) aprobada, cumple `scripts/pre_release_guard.py` (`G1–G5` + `LIC-ISO`), preserva paridad offline en los `8/8` laboratorios Ground-Truth y mantiene el control humano `QA-GIT-GATE-01`.

- [ ] **Paso 1 (`4.1`) — Promoción GA de Proxmox Datacenter Manager (PDM) (`mcp-proxmox-rest`):** Promover las herramientas experimentales RO de federación PDM cuando Proxmox publique un contrato GA estable.
- [ ] **Paso 2 (`4.2`) — Investigación v2 de Organizaciones y Webhooks (`mcp-dockerhub-rest`):** Evaluar el Hito 5 v2 de webhooks de cumplimiento multi-organización y políticas de inmutabilidad una vez estabilizada la API upstream.
- [ ] **Paso 3 (`4.3`) — Seguimiento de Esquemas API Upstream (`mcp-nginx-proxy-manager` y `mcp-mikrotik-rest`):** Actualizar snapshots fijados OpenAPI / RouterOS v7 conforme salgan versiones menores upstream (`NPM v2.18+`, `RouterOS v7.20+`).

---

## 🗑️ Registro de Deprecación de Paquetes Heredados (`REQ-ECO-009`)

| Paquete / Mecanismo Heredado | Estado | Reemplazado Por (Canónico Ola 3) |
| :--- | :---: | :--- |
| **`precicd` (`inicio -i instalar`)** | **Deprecado** *(nuevos despliegues Ops-11X)* | Bootstrap DEB822 nativo → `myapt` + `midocker` + `ops-11x-target-host` / `ops-11x-runner-host` |
| **`cicd` (`deploy` / `rundeploy` / `expect`)** | **Deprecado** *(nuevos despliegues Ops-11X)* | `ops-11x` GitLab CI (`standalone`/`include`) y GitHub Actions CD → `ops-11x-deploy-gate` (SSH `ForceCommand`) |
| **Ansible / Semaphore (`blueprints/ansible-semaphore/`, `bpg/proxmox`)** | **Retirado (`ops-11x v2.0.0`)** | `mcp-proxmox-rest` (`v2.2.0` → `v3.0.2`) + OpenTofu solo AWS/Azure + roles `.deb` (`ops-11x-target-host`, `ops-11x-runner-host`) |
| **`software-properties-common` / `add-apt-repository`** | **Retirado (Ola 3)** | APT DEB822 nativo (`/etc/apt/sources.list.d/sinfallas-stuff.sources` + `/etc/apt/keyrings/sinfallas-stuff.asc`) + `myapt` |
