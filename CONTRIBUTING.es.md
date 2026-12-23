<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🤝 Contribuir a `ops-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](CONTRIBUTING.md) · **Español (Espejo 1:1)**

Gracias por contribuir al **Plano de Control del Ecosistema Ops-11X** (`tecno-consultores/ops-11x-ecosystem`). Este repositorio coordina el orden de olas, los contratos congelados multi-repo, el aislamiento de licencias MIT/GPL, las especificaciones EARS y el historial global de los `13` repositorios de la familia Ops-11X.

---

## 1. Límites Estrictos del Repositorio

- **Solo Gobernanza (`DOCS_ONLY`):** Nunca añadas código de aplicación de runtime, listas granulares de tareas por repositorio (pertenecen al `ROADMAP.{md,es.md}` de cada repo hermano) ni documentación de usuario final (gestionada por `tecno-consultores/docs-11x` vía `propuestas/` y `tecno-consultores/ops-11x-website`).
- **Agentes IA de Codificación:** Los agentes autónomos que operen en el workspace multi-repo deben seguir [AGENTS.md](AGENTS.md).

## 2. Cómo Proponer Cambios

1. **Actualización de Olas y Contratos:** Mantén sincronizados [ROADMAP.es.md](ROADMAP.es.md), [CONTRACTS.es.md](CONTRACTS.es.md) y [CHANGELOG.es.md](CHANGELOG.es.md) con sus canónicos en inglés (`*.md`) y preserva siempre `## [Unreleased]` en ambos changelogs (`G1`).
2. **Especificaciones EARS Multi-Repo (`2+` Repos):** Redacta nuevas especificaciones en [docs/specs/ecosystem/](docs/specs/ecosystem/README.es.md) con `Status: DRAFT`, `Origin: FORWARD`, requisitos medibles `REQ-NNN` y sección `Out of Scope` antes de escribir código en repositorios hermanos.
3. **Paridad Bilingüe y Seguridad (`SEC-06`):** Todo documento `*.md` orientado a humanos requiere espejo 1:1 `*.es.md` con banners recíprocos en las líneas `1–10`, mismo conteo de `H2`/`H3`, cero caracteres BiDi/Tag `SEC-17` y cero secretos o rutas locales del host.
4. **Soberanía Local (`QA-GIT-GATE-01`):** Usa Conventional Commits en inglés (`docs(ecosystem): ...`, `docs(specs): ...`). Nunca añadas workflows de CI que desplieguen o publiquen automáticamente.

## 3. Validación Offline Obligatoria (Regla Cero)

Antes de abrir un Pull Request o finalizar un commit local, ejecuta la suite offline en Docker efímero no-root documentada en [TESTING.es.md](TESTING.es.md):

```bash
make qa-all
```

## 4. Código de Conducta y Seguridad

- Todos los participantes deben cumplir el [Código de Conducta](CODE_OF_CONDUCT.es.md).
- Reporta problemas de seguridad de forma privada siguiendo [SECURITY.es.md](SECURITY.es.md) en lugar de abrir *issues* públicos.
