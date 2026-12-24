# SPDX-License-Identifier: MIT
# Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores)
<!-- QA-11X Standard Governance -->

# 🤖 AI Agent Directives & Ecosystem Control Plane — `ops-11x-ecosystem`

<!-- QA_11X_MCP_CONNECTOR_START -->
## 🤖 QA 11X Thin-Repo Connector (`@sinfallas/mcp-qa-11x`)

Project `ops-11x-ecosystem` enforces **Standard QA-11X** (`tier: enterprise`, stacks: `bash-scripts`). Do NOT duplicate global skills/rules locally in `.agents/`.

- **Language Policy:** Interact in user's prompt language; human docs maintain EN canonical (`*.md`) + 1:1 ES mirrors (`*.es.md`); keep `AGENTS.md` and `.agents/**` concise English.
- **Tier & Routing (`qa-11x-architect` + MCP `qa-11x`):** Announce `[QA-11X | Tier: enterprise | Path: <DOCS_ONLY|MICRO_CHANGE|FULL_11X>]` (`.qa-11x.json` v3). Paths: `DOCS_ONLY`, `MICRO_CHANGE` (`<=3` files), `FULL_11X`.
- **Gates:** (1) **Rule Zero** — run validators in non-root ephemeral Docker (`--rm --restart=no --network none --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`); (2) **Objective Critique** — verify premises against live files/contracts; (3) **`QA-TEST-SYNC-01`** — keep specs, docs, and validators synced; (4) **`QA-GIT-GATE-01`** — local `git commit` only (NEVER auto-`git push`).
<!-- QA_11X_MCP_CONNECTOR_END -->

---

## 1. Purpose & Strict Boundaries

`ops-11x-ecosystem` is the **Global Control Plane** for the **Ops-11X Sovereign Infrastructure & Tooling Family** (Wave 3 Simplified Hybrid Delivery Stack). It coordinates **acyclic waves, frozen contracts, zero-overlap license isolation (`MIT` vs `GPL-3.0-only` vs `GPL-2.0-only`), cross-repo EARS specs, and suite release history**.

- **Lives here:** `ROADMAP.{md,es.md}`, `CONTRACTS.{md,es.md}`, `CHANGELOG.{md,es.md}`, `docs/specs/ecosystem/*.spec.md`, `architecture/ops-11x-ecosystem.calm.json`, and offline control-plane validators.
- **Never lives here:** Runtime product code, end-user docs (`docs-11x/propuestas/` & `ops-11x-website`), or per-repo task checklists.

---

## 2. AI Agent Deployment Readiness Checklist (`REQ-ECO-010`)

Before running an autonomous end-to-end Wave 3 client deployment (with human approval at every security/infra gate), verify this local toolchain and MCP readiness:

- **Local CLIs:**
  1. `mygit` (`--json`, `MYGIT_READ_ONLY=1` for read-only subagents, `QA-GIT-GATE-01` before any `git push`).
  2. `gh` (GitHub CLI) and `glab` (GitLab CLI) for forge PRs, secrets/vars inspection, and workflow runs (never pushing without human approval).
  3. `tofu` (OpenTofu — **cloud-only** AWS/Azure with official providers and DEB822 `cloud-init`; NEVER `bpg/proxmox` or Ansible).
- **Active MCP Servers:**
  - `@sinfallas/mcp-qa-11x` (QA/security/certification)
  - `@sinfallas/mcp-ops-11x` (`v2.0.0`, `9` tools incl. `verify_live_deployment`; read-only / local blueprints only, zero SSH or `tofu apply`)
  - `@sinfallas/mcp-proxmox-rest` (`v2.2.0`, `29` tools incl. `proxmox_provision_guest`, `PVEAPIToken` only, Safe Mode v2 + `PlanStore`, Docker-LXC stopped handoff)
  - `@sinfallas/mcp-nginx-proxy-manager` (Proxy Host + TLS) and `@sinfallas/mcp-mikrotik-rest` (NAT/firewall/WireGuard Safe Mode 60s)
  - Cloudflare MCP (DNS records when applicable)
- **Human Approval Gates:** Enforce `QA-GIT-GATE-01` before any `git push`/release publish, Safe Mode v2 `plan_id` confirmation before Proxmox/MikroTik/NPM live mutations, and manual approval on `environment: production` SSH forced-command deploys (`ops-11x-deploy-gate`).

---

## 3. Mandatory Multi-Repo Operating Loop

1. **Orient Read-Only:** Read `ROADMAP.md`, `CONTRACTS.md`, and `docs-11x/website/docs/llms.txt` (`:ro`).
2. **Spec Before Code (`qa-11x-spec-driven`):** Single-repo → `<repo>/docs/specs/features/*.spec.md`; cross-repo (`2+` repos) → `docs/specs/ecosystem/*.spec.md`.
3. **Verify Inside Target Repo(s) First:** Run all serialized non-root Docker suites + Ground-Truth Labs (`*-lab/harness/run-lab.sh --json all`). Pre-release checklist (`G1–G5`): keep `## [Unreleased]` in `CHANGELOG.{md,es.md}`, run tracked-repo secret scan, verify base-image/lockfile parity, sync Launchpad `bzr/*` mirrors (`midocker`, `myapt`, `mygit`, `ops-11x-{target,runner}-host`) using native DEB822 (`0` `software-properties-common`), and stop at certified local `git commit`.
4. **Close the Loop:** Update `ROADMAP.{md,es.md}`, `CONTRACTS.{md,es.md}`, `CHANGELOG.{md,es.md}`, and drop a single secret-free (`SEC-06`) EN/ES proposal into `docs-11x/propuestas/YYYY-MM-DD-<project>-<slug>.md` (NEVER edit tracked files in `docs-11x`).

---

## 4. Non-Negotiable Ecosystem Vetoes

1. **`OPS-RULE-ZERO` & Zero `docker.sock`:** Serialized non-root ephemeral Docker (`QA_MAX_CONCURRENT_CONTAINERS=1`, `--rm --restart=no --cap-drop=ALL --network none` offline); zero `/var/run/docker.sock`.
2. **`OPS-DEPLOY-GATE-01` (Zero Autonomous Live Mutation):** AI agents and MCP servers NEVER execute unapproved `tofu apply`, unapproved SSH forced-command deploys, destructive remote mutations, or unapproved patching (Ansible/Semaphore retired in `ops-11x v2.0.0`).
3. **`OPS-ZERO-CLEARTEXT-SECRETS-01` (`SEC-06`):** Zero cleartext secrets, `.env` files, or local host paths in Git/logs; SARIF 2.1.0 strips snippets.
4. **License Isolation (`MIT` ↔ `GPL-3.0-only` ↔ `GPL-2.0-only`):** `ops-11x`, `mcp-*`, `myapt` (`MIT`), `HostGrid` (`GPL-3.0-only`), and `mygit` / `midocker` (`GPL-2.0-only`) share `0` runtime libraries; integrate strictly via frozen JSON/SARIF/CLI contracts.
5. **Local Sovereignty (`QA-GIT-GATE-01`) & Manual Launchpad `.deb` Packaging:** Zero autonomous `git push` or GitHub Actions `.deb` APT publishing.
6. **Dual-UX, Token Economy & Bilingual Parity:** `--help` + compact `--json` (`PASS <= 2 KB`, `FAIL <= 8 KB`), `llms.txt <= 4096 B`, `AGENTS.md <= 8192 B`, `8/8` EN/ES pairs.
