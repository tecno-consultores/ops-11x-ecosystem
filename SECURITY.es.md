<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# Política de Seguridad (`SECURITY.es.md`) — `ops-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](SECURITY.md) · **Español (Espejo 1:1)**

## Alcance y Postura de Seguridad

`ops-11x-ecosystem` es un repositorio estrictamente de **documentación y gobernanza (`DOCS_ONLY`)** con cero código de aplicación en runtime, cero credenciales y cero automatización de despliegue.

- **Soberanía Local (`QA-GIT-GATE-01`) y Cero Mutación Autónoma (`OPS-DEPLOY-GATE-01`):** Ningún workflow de CI aquí ejecuta despliegues, publicación de paquetes ni `git push` automático.
- **Cero Secretos (`OPS-ZERO-CLEARTEXT-SECRETS-01` / `SEC-06`):** Nunca se deben versionar tokens reales, llaves privadas, rutas locales del host ni datos de clientes.
- **Cadena de Suministro y Aislamiento de Licencias:** Todos los canales documentados en [CONTRACTS.es.md](CONTRACTS.es.md) exigen digests fijados (`@sha256:` / SHA-40) o sumas criptográficas (`SHA256SUMS`), y los repositorios `MIT`, `GPL-3.0-only` y `GPL-2.0-only` se mantienen estrictamente desacoplados a nivel de código.

## Reporte de Vulnerabilidades

Si descubres un fallo de seguridad que afecte a contratos compartidos o a cualquier repositorio de la familia Ops-11X, repórtalo de forma privada mediante GitHub Security Advisories en el repositorio afectado (`tecno-consultores/*` o `sinfallas/mygit`) en lugar de abrir un *issue* público con detalles de explotación.
