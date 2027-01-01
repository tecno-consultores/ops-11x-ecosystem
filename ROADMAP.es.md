<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Hoja de Ruta Viva del Ecosistema (`ROADMAP.es.md`) — `ops-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](ROADMAP.md) · **Español (Espejo 1:1)**

**Alcance:** Cola global acíclica de coordinación para la familia Ops-11X de Infraestructura Soberana y Tooling (`Wave 0–3` y `Wave 4.1–4.2` — endurecimiento consensuado Ola 0, Stack Híbrido Simplificado `v2.0.0` / `v2.1.2`, `8/8` laboratorios Ground-Truth con `85/85` escenarios PASS offline, guardia determinista anti-regresión pre-release `G1–G5` + `LIC-ISO`, E2E encadenado offline de federación, `mcp-proxmox-rest v3.2.0` PDM 1.0 GA + Guest Blueprints y Pre-Delete Tombstones ADR-0010 + `mcp-proxmox-lab v1.5.0`, `mcp-dockerhub-rest v1.3.0` OCI v1.1 SBOM/Multi-Registry + `mcp-dockerhub-lab v1.2.0`, `mcp-mikrotik-rest v3.1.1` + `mcp-mikrotik-lab v1.2.1`, `mcp-nginx-proxy-manager v1.3.0`, `mygit v2.6.1`, `midocker 0.2.2-1`, `ops-11x-lab v1.2.1` y `myapt v0.2.2` — graduados a [CHANGELOG.es.md](CHANGELOG.es.md)).  
**Ola Activa:** `Wave 4` (`Hito 4 / v2.2.0` — Adopción de APIs GA Upstream y Cola de Mantenimiento del Ecosistema, `67%`)  
**Siguiente Paso en Cola:** Completar el Paso `4.3` (dar seguimiento a esquemas OpenAPI `NPM v2.18+`/`v3` GA y refinamientos REST `RouterOS 7.22+`) y mantener en verde `G1–G5` + E2E de federación en futuras entregas.  
**Registro de Contratos:** [CONTRACTS.es.md](CONTRACTS.es.md) · **Historial Global:** [CHANGELOG.es.md](CHANGELOG.es.md) · **Specs Multi-Repo:** [docs/specs/ecosystem/README.es.md](docs/specs/ecosystem/README.es.md)

> **POLÍTICA DE HOJA DE RUTA VIVA (Patrón A — Estándar QA-11X):**
> 1. Este archivo rastrea **solo olas activas (`🚧 En Progreso`) y planificadas (`⏳ Pendiente`)**. Las tareas granulares permanecen dentro del `ROADMAP.{md,es.md}` de cada repositorio.
> 2. Al alcanzar publicación final y cierre completo, se resume la ola en [CHANGELOG.es.md](CHANGELOG.es.md) (y `CHANGELOG.md`) y se gradúa fuera de `ROADMAP.{md,es.md}`.

---

## 🧭 Resumen de Estado Actual

| Dimensión | Estado Actual |
| :--- | :--- |
| **Línea Base Graduada (`v2.2.0`)** | Todos los hitos `Wave 0–3` y `Wave 4.1–4.2` publicados y certificados en `17` repositorios activos (`ops-11x v2.1.2` + `base-ops-11x:2.1.1`, `myapt v0.2.2`, `HostGrid v0.3.3`, `mcp-proxmox-rest v3.2.0` [`30` tools, PDM 1.0 GA + Guest Blueprints ADR-0010] + `mcp-proxmox-lab v1.5.0` [`9/9`], `mcp-mikrotik-rest v3.1.1` + `mcp-mikrotik-lab v1.2.1`, `mcp-nginx-proxy-manager v1.3.0`, `mcp-dockerhub-rest v1.3.0`, `mygit v2.6.1`, `midocker 0.2.2-1`, `8/8` laboratorios Ground-Truth con `85/85` PASS offline, `scripts/pre_release_guard.py` y `tests/test_federation_e2e.unit.py`). |
| **Ola Activa** | `Wave 4` (`Hito 4 / v2.2.0`) — Pasos `4.1` (PDM 1.0 GA + Guest Blueprints/Pre-Delete Tombstones `v3.2.0`) y `4.2` (comparación SBOM OCI v1.1 + multi-registry opt-in) completados y publicados; Paso `4.3` esperando `NPM v2.18+`/`v3` GA y `RouterOS 7.22+` (`67%`). |
| **Invariantes Congelados de Ola 3 y 2** | `midocker 0.2.2-1`, bootstrap nativo DEB822 de `myapt` (`0` `software-properties-common`), `mcp-proxmox-rest` (`2.2.0` → `v3.2.0`), `ops-11x` (`2.0.0` → `v2.1.2`), guardia pre-release `G1–G5` y `0` acoplamiento de runtime entre licencias (`MIT` ↔ `GPL-3.0-only` ↔ `GPL-2.0-only`). |

---

## 📊 Olas Activas y Planificadas del Ecosistema

| Hito | Nombre de la Ola | Prioridad y Dependencias Multi-Repo | Estado | Progreso |
| :--- | :--- | :--- | :---: | :---: |
| **Hito 4** | Wave 4 (`v2.2.0`) — Integraciones GA Upstream y Endurecimiento Continuo del Ecosistema | P2 · Depende de Wave 2 y Wave 3 (`v2.0.0`, graduadas) y de APIs GA upstream | 🚧 En Progreso | 67% |

---

## 🚧 Hito 4: Wave 4 (`v2.2.0`) — Adopción GA Upstream y Cola de Mantenimiento

**Prioridad:** P2 | **Dependencias:** Wave 2 y Wave 3 (`v2.0.0`, graduadas).  
**Criterios Verificables de Salida:** Toda capacidad condicionada a upstream ingresa mediante especificación EARS (`REQ-NNN`) aprobada, cumple `scripts/pre_release_guard.py` (`G1–G5` + `LIC-ISO`), preserva paridad offline en los `8/8` laboratorios Ground-Truth y mantiene el control humano `QA-GIT-GATE-01`.

- [x] **Paso 1 (`4.1`) — Proxmox PDM 1.0 GA y Guest Blueprints / Pre-Delete Tombstones (`mcp-proxmox-rest v3.1.0` → `v3.2.0` + `mcp-proxmox-lab v1.4.0` → `v1.5.0`):** Promovida la federación solo lectura PDM 1.0 GA (`PDMAPIToken`, `/api2/json/{remotes,resources,ceph,sdn}`, `REQ-124..REQ-126`, escenario `08-pdm-1-ga-federation`) y ampliada a `30` tools en `v3.2.0` (`ADR-0010`, `REQ-127..REQ-135`: `proxmox_export_guest_blueprint` `proxmox_guest_manifest v1.0` en `PROXMOX_MANIFEST_DIR`, `decommission_gate` agnóstico a PBS, `export_manifest` en `proxmox_provision_guest`, deriva por guest en `proxmox_diff_config`, cero `DELETE` de guests), publicado en vivo en GitHub Releases + npmjs + Official MCP Registry y certificado con el escenario `09-guest-blueprints-and-predelete` (`9/9` PASS; `85/85` total de familia).
- [x] **Paso 2 (`4.2`) — Comparación SBOM/Attestations OCI v1.1 y Multi-Registry Opt-In (`mcp-dockerhub-rest v1.3.0` + `mcp-dockerhub-lab v1.2.0`):** Añadida herramienta solo lectura `hub_diff_sbom_attestations` (`37` tools, CycloneDX/SPDX/DSSE `<= 2 MiB`) y `DOCKERHUB_OCI_EXTRA_REGISTRIES` estrictamente opt-in (`GHCR`/`Zot`/`Harbor` con validación anti-SSRF del realm Bearer, `REQ-031..REQ-033`), publicado en vivo y certificado con el escenario `07-sbom-diff-and-optin-oci-v11` (`7/7` PASS).
- [ ] **Paso 3 (`4.3`) — Seguimiento de Esquemas API Upstream (`mcp-nginx-proxy-manager` y `mcp-mikrotik-rest`):** Actualizar snapshots fijados OpenAPI / RouterOS v7 conforme salgan versiones menores upstream (`NPM v2.18+`/`v3` GA — última estable verificada `v2.17.1`; refinamientos REST `RouterOS 7.22+`).

---

## 🗑️ Registro de Deprecación de Paquetes Heredados (`REQ-ECO-009`)

| Paquete / Mecanismo Heredado | Estado | Reemplazado Por (Canónico Ola 3) |
| :--- | :---: | :--- |
| **`precicd` (`inicio -i instalar`)** | **Deprecado** *(nuevos despliegues Ops-11X)* | Bootstrap DEB822 nativo → `myapt` + `midocker` + `ops-11x-target-host` / `ops-11x-runner-host` |
| **`cicd` (`deploy` / `rundeploy` / `expect`)** | **Deprecado** *(nuevos despliegues Ops-11X)* | `ops-11x` GitLab CI (`standalone`/`include`) y GitHub Actions CD → `ops-11x-deploy-gate` (SSH `ForceCommand`) |
| **Ansible / Semaphore (`blueprints/ansible-semaphore/`, `bpg/proxmox`)** | **Retirado (`ops-11x v2.0.0`)** | `mcp-proxmox-rest` (`v2.2.0` → `v3.2.0`) + OpenTofu solo AWS/Azure + roles `.deb` (`ops-11x-target-host`, `ops-11x-runner-host`) |
| **`software-properties-common` / `add-apt-repository`** | **Retirado (Ola 3)** | APT DEB822 nativo (`/etc/apt/sources.list.d/sinfallas-stuff.sources` + `/etc/apt/keyrings/sinfallas-stuff.asc`) + `myapt` |
