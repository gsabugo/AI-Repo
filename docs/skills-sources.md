# Skills sources

Skills in `.claude/skills/` that come from an upstream repo are copied unmodified. To update one, re-copy the whole folder from upstream and update the commit below.

## mattpocock/skills

- Upstream: https://github.com/mattpocock/skills (MIT, see `mattpocock-skills-LICENSE`)
- Copied from commit `d653911` (2026-11-24)

| Skill | Upstream path | Notes |
|-------|---------------|-------|
| `grill-with-docs` | `skills/engineering/grill-with-docs` | User-invoked only (`/grill-with-docs`). Its `SKILL.md` just calls `grilling` and `domain-modeling`. |
| `grilling` | `skills/productivity/grilling` | Supplies the interview. |
| `domain-modeling` | `skills/engineering/domain-modeling` | Supplies the `GLOSSARY.md` and ADR writing, including `GLOSSARY-FORMAT.md` and `ADR-FORMAT.md`. |

**The three go together.** `grill-with-docs` does not work without the other two. Never remove or update only one of them.

## coleam00/excalidraw-diagram-skill

- Upstream: https://github.com/coleam00/excalidraw-diagram-skill (no LICENSE file in the upstream repo)
- Copied from commit `8646fcc` (2026-03-01), installed 2026-11-26

| Skill | Upstream path | Notes |
|-------|---------------|-------|
| `excalidraw-diagram` | repo root (`SKILL.md`, `README.md`, `.gitignore`, `references/`) | Generates `.excalidraw` JSON diagrams. Self-contained. Colors live in `references/color-palette.md` (the one file meant to be customized). |

**Renderer (optional, per machine).** The skill's render-and-check loop needs `uv` and Playwright's Chromium: `cd .claude/skills/excalidraw-diagram/references && uv sync && uv run playwright install chromium`. This creates `references/.venv/`, which the skill's own `.gitignore` keeps out of git. At render time `render_template.html` loads `@excalidraw/excalidraw` from `esm.sh` (unpinned version), so rendering needs internet access.

## Skills written in this repo

| Skill | Based on | Notes |
|-------|----------|-------|
| `grill-with-brain` | `grill-with-docs` | User-invoked only (`/grill-with-brain`). Its `SKILL.md` calls `grilling` and `brain-modeling`. |
| `brain-modeling` | `domain-modeling` | Reads the bank's brain through the `blp_brain` MCP (`buscar`, `leer_nota`, `proyecto`, `novedades`) instead of `GLOSSARY.md`/ADRs. The brain is read-only: the skill writes nothing and closes with a summary in the conversation; `enviar_feedback` is only offered, never sent unprompted. Requires the `blp_brain` connector to be active. |

## Skills imported from local packages

| Skill | Source | Notes |
|-------|--------|-------|
| `grillme-blp` | Plugin package `Grillame-blp-v1` (skill `grillame-blp`), installed 2026-11-26 | Renamed to `grillme-blp` (only the `name` field changed; content as received). Spanish-language interview ("grillame") for non-technical bank staff: short survey (`relevamiento`) or functional spec with the BLP methodology (dev `.md`/HTML + business HTML/PDF). Self-contained; refers to a `marca-blp` skill for branding that is not in this repo. |

`grill-with-brain` also depends on `grilling` (from mattpocock/skills, above): keep it with the other two.

## Artifacts written by the upstream skills

Artifacts `grill-with-docs` and `domain-modeling` write into a repo: `GLOSSARY.md` (or `GLOSSARY-MAP.md` for multi-context repos) at the root, and ADRs under `docs/adr/`. They are created only when the first term or decision is settled.
