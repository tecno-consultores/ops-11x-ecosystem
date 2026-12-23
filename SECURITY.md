<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# Security Policy (`SECURITY.md`) — `ops-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](SECURITY.es.md)

## Scope & Security Posture

`ops-11x-ecosystem` is a strictly **documentation and governance (`DOCS_ONLY`)** repository containing zero runtime application code, zero credentials, and zero deployment automation.

- **Local Sovereignty (`QA-GIT-GATE-01`) & Zero Autonomous Mutation (`OPS-DEPLOY-GATE-01`):** No CI workflow here runs deployments, package publishing, or automated `git push`.
- **Zero Secrets (`OPS-ZERO-CLEARTEXT-SECRETS-01` / `SEC-06`):** Real API tokens, signing keys, host filesystem paths, or customer data must never be committed here.
- **Supply-Chain & License Isolation:** All distribution channels documented in [CONTRACTS.md](CONTRACTS.md) enforce pinned digests (`@sha256:` / SHA-40) or cryptographic checksums (`SHA256SUMS`), and `MIT` / `GPL-3.0-only` / `GPL-2.0-only` repositories remain strictly decoupled at the code level.

## Reporting a Vulnerability

If you discover a security flaw affecting cross-repo contracts or any repository in the Ops-11X family, report it privately via GitHub Security Advisories on the affected repository (`tecno-consultores/*` or `sinfallas/mygit`) rather than opening a public issue with exploit details.
