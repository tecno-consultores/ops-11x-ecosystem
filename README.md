<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗼 `ops-11x-ecosystem` — Global Control Plane

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](README.es.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-46b074.svg)](LICENSE)
[![Tier: Enterprise](https://img.shields.io/badge/QA--11X-Enterprise-22d3ee.svg)](.qa-11x.json)
[![Local Sovereignty](https://img.shields.io/badge/Policy-QA--GIT--GATE--01-0ea5e9.svg)](SECURITY.md)

**Global governance control plane, acyclic wave roadmap, shared artifact contracts registry, MIT/GPL license isolation policy, cross-repo EARS specs index, and suite-level changelog for all `13` repositories of the Ops-11X Sovereign Infrastructure & Tooling Family.**

> **Looking for end-user documentation and installation guides?** Visit the **Unified 11X Technical Docs** at **[`docs-11x.tecnoconsultores.net`](https://docs-11x.tecnoconsultores.net/ops-11x/)** (`tecno-consultores/docs-11x`) and the Ops-11X Product Portal at **[`ops-11x.tecnoconsultores.net`](https://ops-11x.tecnoconsultores.net/)** (`tecno-consultores/ops-11x-website`). This repository is the **governance & execution control plane** for maintainers and AI coding agents — it contains zero application code and never duplicates per-repository task checklists.

---

## 🗺️ Official 13-Repository Ecosystem Map

| Role | Repository | License | Latest Tag | Distribution Channel(s) |
| :--- | :--- | :---: | :---: | :--- |
| **Control Plane** | [`tecno-consultores/ops-11x-ecosystem`](https://github.com/tecno-consultores/ops-11x-ecosystem) | `MIT` | `v1.0.0` | Git (`DOCS_ONLY` governance) |
| **Core Engine** | [`tecno-consultores/ops-11x`](https://github.com/tecno-consultores/ops-11x) | `MIT` | `v1.1.2` | PyPI (`ops-11x`), npmjs (`@sinfallas/mcp-ops-11x`) + MCP Registry, Docker Hub (`sinfallas/base-ops-11x`), Launchpad PPA (`1.1.0-1`) |
| **Day-2 Fleet CP** | [`tecno-consultores/HostGrid`](https://github.com/tecno-consultores/HostGrid) | `GPL-3.0-only` | `v0.3.2` | GitHub Releases (static Go binaries, `.deb`/`.rpm`, CycloneDX SBOM), Docker Hub multi-arch (`sinfallas/hostgrid-{server,web,relay}`) |
| **Hypervisor MCP** | [`tecno-consultores/mcp-proxmox-rest`](https://github.com/tecno-consultores/mcp-proxmox-rest) | `MIT` | `v1.2.1` | npmjs (`@sinfallas/mcp-proxmox-rest`) + MCP Registry (`28` tools) |
| **Network MCP** | [`tecno-consultores/mcp-mikrotik-rest`](https://github.com/tecno-consultores/mcp-mikrotik-rest) | `MIT` | `v2.0.1` | npmjs (`@sinfallas/mcp-mikrotik-rest`) + MCP Registry (`29` tools) |
| **Edge Proxy MCP** | [`tecno-consultores/mcp-nginx-proxy-manager`](https://github.com/tecno-consultores/mcp-nginx-proxy-manager) | `MIT` | `v1.0.0` | npmjs (`@sinfallas/mcp-nginx-proxy-manager`) + MCP Registry (`39` tools) |
| **GitOps Peer** | [`sinfallas/mygit`](https://github.com/sinfallas/mygit) | `GPL-2.0-only` | `v2.5.2` | PyPI (`mygit-cli`), GitHub Releases, Launchpad PPA (`ppa:sinfallas/stuff`, `2.5.2-1`) |
| **Ground-Truth Lab** | [`tecno-consultores/ops-11x-lab`](https://github.com/tecno-consultores/ops-11x-lab) | `MIT` | `v1.0.0` | Local Git clone + Rule Zero Docker (`6/6` scenarios) |
| **Ground-Truth Lab** | [`tecno-consultores/hostgrid-lab`](https://github.com/tecno-consultores/hostgrid-lab) | `GPL-3.0-only` | `v1.0.0` | Local Git clone + Rule Zero Docker (`7/7` scenarios) |
| **Ground-Truth Lab** | [`tecno-consultores/mcp-proxmox-lab`](https://github.com/tecno-consultores/mcp-proxmox-lab) | `MIT` | `v1.0.0` | Local Git clone + Rule Zero Docker (`6/6` scenarios) |
| **Ground-Truth Lab** | [`tecno-consultores/mcp-mikrotik-lab`](https://github.com/tecno-consultores/mcp-mikrotik-lab) | `MIT` | `v1.0.0` | Local Git clone + Rule Zero Docker (`7/7` scenarios) |
| **Ground-Truth Lab** | [`sinfallas/mygit-lab`](https://github.com/sinfallas/mygit-lab) | `GPL-2.0-only` | `v1.0.0` | Local Git clone + Rule Zero Docker (`6/6` scenarios) |
| **Public Portal** | [`tecno-consultores/ops-11x-website`](https://github.com/tecno-consultores/ops-11x-website) | `MIT` | `v1.1.0` | Cloudflare Pages (`https://ops-11x.tecnoconsultores.net/`) |

---

## 🧭 Control Plane Documents

- **[`ROADMAP.md`](ROADMAP.md):** Active and planned ecosystem waves, cross-repo dependencies, and exit gates.
- **[`CONTRACTS.md`](CONTRACTS.md):** Registry of frozen cross-repo artifact contracts, distribution channels, and MIT/GPL-3.0/GPL-2.0 isolation rules.
- **[`CHANGELOG.md`](CHANGELOG.md):** Global suite-level changelog recording wave closures and governance milestones.
- **[`docs/specs/ecosystem/README.md`](docs/specs/ecosystem/README.md):** Index and authoring policy for cross-repo EARS (`REQ-NNN`) specifications.
- **[`AGENTS.md`](AGENTS.md):** Mandatory operating protocol, pre-release anti-regression checklist, and vetoes for AI agents.
- **[`TESTING.md`](TESTING.md)** & **[`SECURITY.md`](SECURITY.md):** Offline Docker governance validation and local-sovereignty guarantees (`OPS-RULE-ZERO`, `QA-GIT-GATE-01`, `SEC-06`).
- **[`CONTRIBUTING.md`](CONTRIBUTING.md)** & **[`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md):** Human & AI contribution guidelines and community standards.

---

## 🛡️ Non-Negotiable Ecosystem Invariants

- **Local Sovereignty (`QA-GIT-GATE-01`) & Zero Autonomous Live Mutation (`OPS-DEPLOY-GATE-01`):** AI agents and MCP servers never run live `ansible-playbook`, `tofu apply`, unapproved patching, or autonomous `git push` / registry publishing.
- **Rule Zero & Zero `docker.sock` (`OPS-RULE-ZERO`):** Every linter, test suite, and Ground-Truth Lab runs inside pinned `@sha256:` non-root ephemeral Docker containers serialized `1` container at a time (`QA_MAX_CONCURRENT_CONTAINERS=1`, `--network none` offline).
- **Strict License Boundary Isolation:** `MIT` (`ops-11x`, `mcp-*`), `GPL-3.0-only` (`HostGrid`), and `GPL-2.0-only` (`mygit`) repositories share zero runtime code and integrate strictly via frozen JSON/SARIF/CLI contracts.
- **Single-Writer Technical Docs (`docs-11x`):** Sibling sessions never mutate tracked files inside `docs-11x`; verified updates enter via secret-free EN/ES Markdown proposals in `docs-11x/propuestas/`.

---

## License

MIT License — Copyright (C) 2026 Jesus Palencia (Creado en Tecno Consultores). See [LICENSE](LICENSE).
