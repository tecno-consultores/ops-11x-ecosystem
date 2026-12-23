# SPDX-License-Identifier: MIT
# Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores)
<!-- QA-11X Standard Governance -->

# 🤖 AI Agent Directives & Ecosystem Control Plane — `ops-11x-ecosystem`

<!-- QA_11X_MCP_CONNECTOR_START -->
## 🤖 QA 11X Thin-Repo Connector (`@sinfallas/mcp-qa-11x`)

Project `ops-11x-ecosystem` enforces **Standard QA-11X** (`tier: enterprise`, stacks: `bash-scripts`). Do NOT duplicate global skills/rules locally in `.agents/`.

- **Language Policy:** Interact in user's prompt language; human docs maintain EN canonical (`*.md`) + 1:1 ES mirrors (`*.es.md`); keep `AGENTS.md` and `.agents/**` concise English.
- **Tier & Routing (`qa-11x-architect` + MCP `qa-11x`):** Announce `[QA-11X | Tier: enterprise | Path: <DOCS_ONLY|MICRO_CHANGE|FULL_11X>]` (`.qa-11x.json` v3). Paths: `DOCS_ONLY` (`0` heavy suites; validate roadmap/bilingual parity in Docker), `MICRO_CHANGE` (`<=3` files), `FULL_11X`.
- **Gates:** (1) **Rule Zero** — run validators in non-root ephemeral Docker (`--rm --restart=no --network none --cap-drop=ALL`, serialized `QA_MAX_CONCURRENT_CONTAINERS=1`); (2) **Objective Critique** — verify premises against live files/contracts; (3) **`QA-TEST-SYNC-01`** — keep specs, docs, and validators synced; (4) **`QA-GIT-GATE-01`** — local `git commit` only (NEVER auto-`git push`).
<!-- QA_11X_MCP_CONNECTOR_END -->

---

## 1. Purpose & Strict Boundaries of This Repository

`ops-11x-ecosystem` is the **Global Control Plane** for the **13-repository Ops-11X Sovereign Infrastructure & Tooling Family** (`11` `tecno-consultores/*` repos + `2` governed `sinfallas/*` `mygit` tooling peers). It coordinates **execution waves, shared artifact contracts, license boundaries (`MIT` vs `GPL-3.0-only` vs `GPL-2.0-only`), cross-repo EARS specs, and suite release history**.

- **What LIVES here:**
  1. `ROADMAP.{md,es.md}` — Active and planned acyclic ecosystem waves, cross-repo dependencies, and exit gates.
  2. `CONTRACTS.{md,es.md}` — Registry of cross-repo JSON/SARIF/Federation/Lab contracts, distribution channels, and license isolation boundaries.
  3. `CHANGELOG.{md,es.md}` — Global suite-level wave and governance milestones (never per-patch noise).
  4. `docs/specs/ecosystem/*.spec.md` — Cross-repo EARS specifications (`REQ-NNN`) spanning `2+` repositories.
- **What NEVER lives here (anti-bloat vetoes):**
  - **NO runtime product code** (belongs in `ops-11x`, `HostGrid`, `mcp-*`, `mygit`, and `*-lab`).
  - **NO end-user technical docs or product marketing pages** (owned by `tecno-consultores/docs-11x` via its single-writer inbox `propuestas/` and `tecno-consultores/ops-11x-website`).
  - **NO duplicated per-repository task checklists** (remain inside each sibling repo's `ROADMAP.{md,es.md}`).

---

## 2. Mandatory AI Agent Operating Protocol (Multi-Repo Sessions)

Whenever you work on any task touching the Ops-11X family, follow this 4-step loop:

1. **Orient First (Read-Only):**
   - Read `ROADMAP.md` and `CONTRACTS.md` to confirm the active wave, contract freeze states, and license boundaries (`MIT` / `GPL-3.0-only` / `GPL-2.0-only` — `0` code coupling across licenses).
   - Consult `docs-11x/website/docs/llms.txt` strictly read-only for canonical cross-project references.
2. **Spec Before Code (SDD / EARS — `qa-11x-spec-driven`):**
   - Single-repo feature → `<repo>/docs/specs/features/<slug>.spec.md`.
   - Cross-repo contract/workflow (`2+` repos) → `ops-11x-ecosystem/docs/specs/ecosystem/<slug>.spec.md`.
3. **Execute & Verify Inside Target Repo(s) First:**
   - Run all linters, unit/integration/E2E/mutation suites, and the repo's Ground-Truth Lab (`*-lab/run-lab.sh --json all`) inside serialized non-root ephemeral Docker (`QA_MAX_CONCURRENT_CONTAINERS=1`, `--network none` offline).
   - **Pre-Release Anti-Regression Checklist (Mandatory before any release commit/tag):**
     1. **Keep `## [Unreleased]`** above the new `## [X.Y.Z]` heading in `CHANGELOG.{md,es.md}` so `certify_11x_gate` stays green on clean CI checkouts.
     2. **Run full tracked-repo secret scan** (`./scripts/verificar-secretos.sh` against `git ls-files`) so synthetic test fixtures use dynamic concatenation or `# qa-secret-fixture-ok`.
     3. **Verify base-image & lockfile parity** after any `sinfallas/base-*` digest update (e.g., `pnpm pack` under `npm-shield.sh`, Playwright/axe-core in `devDependencies`, explicit `-v "$TMP_DIR:$TMP_DIR"` mounts).
     4. **Check all distribution channels** for the repo (`PyPI`, `npmjs`, `Official MCP Registry`, `Docker Hub`, `GitHub Releases`, and Launchpad `.deb` mirror repos under `bzr/*` preserving Ubuntu `24.04` `setuptools>=61.0` compatibility).
   - Stop at a certified local `git commit` (`QA-GIT-GATE-01` — NEVER auto-`git push`, `npm publish`, `uv publish`, or `docker push` without explicit operator authorization).
4. **Close the Loop in `ops-11x-ecosystem` & `docs-11x`:**
   - Update wave status in `ROADMAP.{md,es.md}`, contract freezes in `CONTRACTS.{md,es.md}`, and wave closures in `CHANGELOG.{md,es.md}`.
   - Drop a secret-free (`SEC-06`) EN/ES Markdown proposal into `docs-11x/propuestas/YYYY-MM-DD-<project>-<slug>.md` (never edit tracked files inside `docs-11x` from sibling sessions).

---

## 3. Non-Negotiable Ecosystem Vetoes (All 13 Repos)

1. **`OPS-RULE-ZERO` & Zero `docker.sock`:** Serialized non-root ephemeral Docker (`QA_MAX_CONCURRENT_CONTAINERS=1`, `--rm --restart=no --cap-drop=ALL --network none` offline); zero `/var/run/docker.sock` inside agent, build, or QA containers.
2. **`OPS-DEPLOY-GATE-01` (Zero Autonomous Live Mutation):** AI agents and MCP servers NEVER run live `ansible-playbook`, `tofu apply`, destructive remote mutations, or unapproved patching without human Maker-Checker / Safe Mode / explicit operator confirmation.
3. **`OPS-ZERO-CLEARTEXT-SECRETS-01` (`SEC-06`):** Zero cleartext secrets, `.env` files, or private keys in Git or logs; all exported SARIF 2.1.0 payloads strip snippets and redact secrets/PII.
4. **License Isolation (`MIT` ↔ `GPL-3.0-only` ↔ `GPL-2.0-only`):** `ops-11x` & `mcp-*` (`MIT`), `HostGrid` (`GPL-3.0-only`), and `mygit` (`GPL-2.0-only`) integrate **exclusively** via frozen JSON/SARIF/CLI artifact contracts (`0` shared runtime libraries).
5. **Local Sovereignty (`QA-GIT-GATE-01`) & Manual Launchpad `.deb` Packaging:** Zero autonomous `git push` or `.deb` GitHub Actions publishing to APT; Ubuntu PPA packages (`ppa:sinfallas/stuff`) sync cleanly to dedicated Launchpad Git repos.
6. **Dual-UX, Token Economy & Bilingual Parity:** CLIs/labs enforce `--help` + compact ANSI-free `--json` (`PASS <= 2 KB`, `FAIL <= 8 KB`), root `llms.txt <= 4 KB`, `AGENTS.md <= 8 KB`, and EN/ES parity (`*.md` + `*.es.md`).
