<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗼 `ops-11x-ecosystem` — Global Control Plane

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](README.es.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-46b074.svg)](LICENSE)
[![Tier: Enterprise](https://img.shields.io/badge/QA--11X-Enterprise-22d3ee.svg)](.qa-11x.json)
[![Local Sovereignty](https://img.shields.io/badge/Policy-QA--GIT--GATE--01-0ea5e9.svg)](SECURITY.md)

**Global governance control plane, acyclic wave roadmap, shared artifact contracts registry, MIT/GPL license isolation policy, cross-repo EARS specs index, and suite-level changelog for the Ops-11X Sovereign Infrastructure & Tooling Family (Wave 3 Simplified Hybrid Delivery Stack).**

> **Looking for end-user documentation and installation guides?** Visit the **Unified 11X Technical Docs** at **[`docs-11x.tecnoconsultores.net`](https://docs-11x.tecnoconsultores.net/ops-11x/)** (`tecno-consultores/docs-11x`) and the Ops-11X Product Portal at **[`ops-11x.tecnoconsultores.net`](https://ops-11x.tecnoconsultores.net/)** (`tecno-consultores/ops-11x-website`). This repository is the **governance & execution control plane** for maintainers and AI coding agents — it contains zero application code and never duplicates per-repository task checklists.

---

## 🗺️ Official Ecosystem Repository & Package Map

| Role | Repository / Package | License | Current Version | Distribution Channel(s) |
| :--- | :--- | :---: | :---: | :--- |
| **Control Plane** | [`tecno-consultores/ops-11x-ecosystem`](https://github.com/tecno-consultores/ops-11x-ecosystem) | `MIT` | `v2.2.0` | Git (`DOCS_ONLY` governance, `G1-G5` guard, Chained Federation E2E) |
| **Core Engine** | [`tecno-consultores/ops-11x`](https://github.com/tecno-consultores/ops-11x) | `MIT` | `v2.1.2` | PyPI (`ops-11x`), npmjs (`@sinfallas/mcp-ops-11x`, `9` tools) + MCP Registry, Docker Hub multi-arch (`sinfallas/base-ops-11x:2.1.1`, `13` tools, zero Ansible), Launchpad PPA (`ops-11x-{target,runner}-host` `2.1.2-1`) |
| **Day-0/1 APT CLI** | [`tecno-consultores/myapt`](https://github.com/tecno-consultores/myapt) | `MIT` | `v0.2.2` | GitHub Releases, Launchpad PPA (`ppa:sinfallas/stuff`, `myapt` `0.2.2-1`, native DEB822, zero `software-properties-common`) |
| **Docker Role `.deb`** | `midocker` (Launchpad PPA) | `GPL-2.0-only` | `0.2.2-1` | Launchpad PPA (`ppa:sinfallas/stuff`, `debhelper-compat (= 13)`, `daemon.json` log rotation, human UID `>= 1000` docker group) |
| **Day-2 Fleet CP** | [`tecno-consultores/HostGrid`](https://github.com/tecno-consultores/HostGrid) | `GPL-3.0-only` | `v0.3.3` | GitHub Releases (static Go binaries, CycloneDX SBOM), Docker Hub multi-arch (`sinfallas/hostgrid-{server,web,relay}`), Launchpad PPA (`hostgrid-{agent,relay}` `0.3.3-1`) |
| **Hypervisor MCP** | [`tecno-consultores/mcp-proxmox-rest`](https://github.com/tecno-consultores/mcp-proxmox-rest) | `MIT` | `v3.2.0` | npmjs (`@sinfallas/mcp-proxmox-rest`, `30` tools incl. PDM 1.0 GA federation, `proxmox_provision_guest` & `proxmox_export_guest_blueprint` ADR-0010) + MCP Registry |
| **Network MCP** | [`tecno-consultores/mcp-mikrotik-rest`](https://github.com/tecno-consultores/mcp-mikrotik-rest) | `MIT` | `v3.1.1` | npmjs (`@sinfallas/mcp-mikrotik-rest`, `30` tools incl. RouterOS v7 singletons, `on-link` allowlist, elicitation diagnostics & `mikrotik_plan_maintenance_waves`) + MCP Registry |
| **Edge Proxy MCP** | [`tecno-consultores/mcp-nginx-proxy-manager`](https://github.com/tecno-consultores/mcp-nginx-proxy-manager) | `MIT` | `v1.3.0` | npmjs (`@sinfallas/mcp-nginx-proxy-manager`, `40` tools incl. `npm_batch_fleet_audit`, OIDC JWKS) + MCP Registry |
| **Registry MCP** | [`tecno-consultores/mcp-dockerhub-rest`](https://github.com/tecno-consultores/mcp-dockerhub-rest) | `MIT` | `v1.3.0` | npmjs (`@sinfallas/mcp-dockerhub-rest`, `37` tools incl. `hub_diff_sbom_attestations` & opt-in OCI v1.1) + MCP Registry |
| **GitOps Peer** | [`sinfallas/mygit`](https://github.com/sinfallas/mygit) | `GPL-2.0-only` | `v2.6.1` | PyPI (`mygit-cli`), GitHub Releases, Launchpad PPA (`ppa:sinfallas/stuff`, `2.6.1-1`) |
| **Ground-Truth Lab** | [`tecno-consultores/ops-11x-lab`](https://github.com/tecno-consultores/ops-11x-lab) | `MIT` | `v1.2.1` | Local Git clone + Rule Zero Docker (`8/8` scenarios) |
| **Ground-Truth Lab** | [`tecno-consultores/myapt-lab`](https://github.com/tecno-consultores/myapt-lab) | `MIT` | `v0.2.2` | Local Git clone + Rule Zero Docker (`35/35` scenarios) |
| **Ground-Truth Lab** | [`tecno-consultores/hostgrid-lab`](https://github.com/tecno-consultores/hostgrid-lab) | `GPL-3.0-only` | `v1.1.0` | Local Git clone + Rule Zero Docker (`7/7` scenarios) |
| **Ground-Truth Lab** | [`tecno-consultores/mcp-proxmox-lab`](https://github.com/tecno-consultores/mcp-proxmox-lab) | `MIT` | `v1.5.0` | Local Git clone + Rule Zero Docker (`9/9` scenarios + opt-in `live`) |
| **Ground-Truth Lab** | [`tecno-consultores/mcp-mikrotik-lab`](https://github.com/tecno-consultores/mcp-mikrotik-lab) | `MIT` | `v1.2.1` | Local Git clone + Rule Zero Docker (`7/7` scenarios) |
| **Ground-Truth Lab** | [`tecno-consultores/mcp-nginx-proxy-manager-lab`](https://github.com/tecno-consultores/mcp-nginx-proxy-manager-lab) | `MIT` | `v1.0.0` | Local Git clone + Rule Zero Docker (`6/6` scenarios) |
| **Ground-Truth Lab** | [`tecno-consultores/mcp-dockerhub-lab`](https://github.com/tecno-consultores/mcp-dockerhub-lab) | `MIT` | `v1.2.0` | Local Git clone + Rule Zero Docker (`7/7` scenarios) |
| **Ground-Truth Lab** | [`sinfallas/mygit-lab`](https://github.com/sinfallas/mygit-lab) | `GPL-2.0-only` | `v1.1.0` | Local Git clone + Rule Zero Docker (`6/6` scenarios) |
| **Public Portal** | [`tecno-consultores/ops-11x-website`](https://github.com/tecno-consultores/ops-11x-website) | `MIT` | `v1.1.0` | Cloudflare Pages (`https://ops-11x.tecnoconsultores.net/`) |

> **Ground-Truth Labs Baseline (`QA-LAB-11X-STD`):** `8/8` independent offline laboratories · **`85/85` offline scenarios PASS** under serialized non-root Rule Zero Docker (`--network none`).

---

## 🚀 Day-0 Ubuntu Host Bootstrap (Native DEB822 — `REQ-ECO-011`)

New Ubuntu `24.04` (`noble`) and `26.04` (`resolute`) hosts configure `ppa:sinfallas/stuff` via native APT DEB822 and an isolated keyring — without installing legacy `software-properties-common` or `add-apt-repository`:

```bash
sudo install -d -m 0755 /etc/apt/keyrings
curl -fsSL "https://keyserver.ubuntu.com/pks/lookup?op=get&search=0x6CBDF4AC1D98F36A67068B77AF4A89A7FBBEBFF2" | sudo tee /etc/apt/keyrings/sinfallas-stuff.asc >/dev/null
printf 'Types: deb\nURIs: https://ppa.launchpadcontent.net/sinfallas/stuff/ubuntu\nSuites: %s\nComponents: main\nSigned-By: /etc/apt/keyrings/sinfallas-stuff.asc\n' "$(. /etc/os-release && printf '%s' "${VERSION_CODENAME}")" | sudo tee /etc/apt/sources.list.d/sinfallas-stuff.sources >/dev/null
sudo apt-get update && sudo apt-get install -y myapt
```

Once `myapt` is installed, provision target hosts with `myapt install midocker ops-11x-target-host` or isolated LAN Runner Hubs with `myapt install midocker ops-11x-runner-host`.

---

## 🧭 Control Plane Documents

- **[`ROADMAP.md`](ROADMAP.md):** Active and planned ecosystem waves (including Wave 3 dependency graph), legacy deprecations, and exit gates.
- **[`CONTRACTS.md`](CONTRACTS.md):** Registry of frozen cross-repo artifact contracts (`v1.0.0`, `v1.1.0`, `v2.0.0`), zero-overlap ownership matrix, deprecation registry, distribution channels, and MIT/GPL-3.0/GPL-2.0 isolation rules.
- **[`CHANGELOG.md`](CHANGELOG.md):** Global suite-level changelog recording wave closures and governance milestones.
- **[`docs/specs/ecosystem/README.md`](docs/specs/ecosystem/README.md):** Index and authoring policy for cross-repo EARS (`REQ-NNN`) specifications.
- **[`AGENTS.md`](AGENTS.md):** Mandatory operating protocol, AI-agent toolchain readiness checklist (`REQ-ECO-010`), pre-release anti-regression checklist, and vetoes.
- **[`TESTING.md`](TESTING.md)** & **[`SECURITY.md`](SECURITY.md):** Offline Docker governance validation and local-sovereignty guarantees (`OPS-RULE-ZERO`, `QA-GIT-GATE-01`, `SEC-06`).
- **[`CONTRIBUTING.md`](CONTRIBUTING.md)** & **[`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md):** Human & AI contribution guidelines and community standards.

---

## 🛡️ Non-Negotiable Ecosystem Invariants

- **Local Sovereignty (`QA-GIT-GATE-01`) & Zero Autonomous Live Mutation (`OPS-DEPLOY-GATE-01`):** AI agents and MCP servers never run live `tofu apply`, unapproved SSH forced-command deploys, unapproved patching, or autonomous `git push` / registry publishing (Safe Mode v2 human approval required at infrastructure gates).
- **Rule Zero & Zero `docker.sock` (`OPS-RULE-ZERO`):** Every linter, test suite, and Ground-Truth Lab runs inside pinned `@sha256:` non-root ephemeral Docker containers serialized `1` container at a time (`QA_MAX_CONCURRENT_CONTAINERS=1`, `--network none` offline).
- **Strict License Boundary Isolation:** `MIT` (`ops-11x`, `mcp-*`, `myapt`), `GPL-3.0-only` (`HostGrid`), and `GPL-2.0-only` (`mygit`, `midocker`) packages share zero runtime code and integrate strictly via frozen JSON/SARIF/CLI contracts.
- **Single-Writer Technical Docs (`docs-11x`):** Sibling sessions never mutate tracked files inside `docs-11x`; verified updates enter via secret-free EN/ES Markdown proposals in `docs-11x/propuestas/`.

---

## License

MIT License — Copyright (C) 2026 Jesus Palencia (Creado en Tecno Consultores). See [LICENSE](LICENSE).
