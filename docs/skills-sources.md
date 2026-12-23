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
| `create-commit-message`, `create-pull-request`, `create-release-notes` | The skills of the same name in `blp-api-promociones` (commit `718849b`), compared with those of the API template and `blp-api-prestamos` | Same formats, with nothing predefined: repo, issue key, reviewers, assignee, Jira data and environments are resolved from the target repo or asked. A repo's own version of the skill wins. Also cover GitLab repos and repos without a commit convention. The copies in those repos stay; port improvements by hand. |

## Agents written in this repo

| Agent | Based on | Notes |
|-------|----------|-------|
| `wiki-maintainer` | `wiki-maintainer` of `blp-api-template-spring-boot-3.5.16` (commit `e9172b9`), itself a general version of `promociones-wiki-maintainer` in `blp-api-promociones` | Works on any repo under `repos/` and writes only inside that repo. Adds to the original: choosing the target repo, giving way to the repo's own documentation agent, `requirements/` pages, and `open-questions.md` as part of the structure. The copies in those repos stay for whoever works inside them; port improvements by hand. |

## Skills imported from local packages

| Skill | Source | Notes |
|-------|--------|-------|
| `grillme-blp` | Plugin package `Grillame-blp-v1` (skill `grillame-blp`), installed 2026-11-26 | Renamed to `grillme-blp` (only the `name` field changed; content as received). Spanish-language interview ("grillame") for non-technical bank staff: short survey (`relevamiento`) or functional spec with the BLP methodology (dev `.md`/HTML + business HTML/PDF). Self-contained; refers to a `marca-blp` skill for branding that is not in this repo. |

## Plugins in this repo

Plugins live under `plugins/<name>/`, copied unmodified, and are listed in the repo's marketplace `.claude-plugin/marketplace.json` (marketplace `home-repo`). To update one, replace the whole folder with the new package (its version lives in its own `plugin.json`) and run `claude plugin validate ./` from the repo root.

`.claude/settings.json` declares the marketplace (`directory` source, path `./`) and enables its plugins for the project. Each person, once per machine, after trusting the folder: `claude plugin install discovery-tecro@home-repo --scope project` (or `/plugin` inside a session). The plugin is read in place from `plugins/`, so a `git pull` updates it; run `/reload-plugins` in an open session.

| Plugin | Version | Source | Notes |
|--------|---------|--------|-------|
| `discovery-tecro` | 0.1.1 | Package `discovery-tecro-0.1.1.plugin` (Equipo TECRO-BLP), installed 2026-12-04 | Nine skills for the discovery of a new TECRO-BLP project, distilled from SEPADIG: `guia-discovery` (entry point), `iniciar-discovery`, `ingerir-fuente`, `gestionar-dudas`, `redactar-alcance`, `estimar-proyecto`, `redactar-funcional`, `generar-tickets`, `revisar-consistencia`. Invoked with the plugin prefix, e.g. `/discovery-tecro:guia-discovery`. See below. |

**discovery-tecro: how it runs here.**

- **Roles.** The skills were written for Cowork ("Cowork is the manager; Claude Code in the repo implements and is the only one that operates Jira"). Used from this Home Repo, the session plays the Cowork role: it writes documents, drafts and prompts, and never creates tickets in Jira. Loading into Jira is done by Claude Code inside the target repo, only after the PM/TL's explicit "aprobado".
- **Output.** Each discovery project is one folder `generados/<YYYY-MM-DD>-discovery-<cod>/` (date of the kickoff, `<cod>` the project's short code), holding the plugin's tree (`00-gobierno/`, `01-discovery/`, `02-alcance/`, `wiki/`…). Later tasks of the same project keep writing into that folder. It is git-ignored: anything that must last goes to the project's repo, Confluence or Drive.
- **Inputs.** Client material is read from `otras-fuentes/` and copied, unmodified, into the project's `01-discovery/input-cliente/` or `11-reuniones/transcripts/`; `otras-fuentes/` itself is never written.
- **Overlap with `grillme-blp`.** Both write functional specs. `grillme-blp` interviews non-technical bank staff and produces a short survey or a BLP-methodology functional (HTML/PDF). `redactar-funcional` writes the functional of one MVP inside a discovery project, as the basis for Jira tickets.
- **Optional PDF.** `estimar-proyecto/scripts/render_propuesta.py` renders a proposal to PDF with the TECRO look. Needs `reportlab` and `fonttools`; no network calls. The font is Space Grotesk (OFL, license in `assets/OFL.txt`).
- `estimar-proyecto/references/formato-equipo-tecro.md` links to three internal Google Docs (Sepadig, Mailing and PPEE proposals) used only as format references.

`grill-with-brain` also depends on `grilling` (from mattpocock/skills, above): keep it with the other two.

## Artifacts written by the upstream skills

Artifacts `grill-with-docs` and `domain-modeling` write into a repo: `GLOSSARY.md` (or `GLOSSARY-MAP.md` for multi-context repos) at the root, and ADRs under `docs/adr/`. They are created only when the first term or decision is settled.
