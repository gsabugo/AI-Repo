# Home Repo

This is the Home Repo: the one place that holds the shared skills, steering files and docs for our repos. Agents are started **here**, not inside a single repo. Each repo listed below keeps its own code, history, remote and issue tracker; this repo only points at them.

## How to work from here

- Repos live under `./repos/` (git-ignored). If a repo is missing at its path, clone it there from the remote listed below. If it is already there, work in it directly.
- Before changing a repo, read its own `CLAUDE.md` / `AGENTS.md`: those rules win for that repo's code. Rules in this file apply to cross-repo work.
- Each repo is cloned once.
- Never read or print secrets (`.env`, credentials, tokens) in any repo.
- Do not push, open PRs or touch remotes unless asked explicitly.
- Language by host: in repos hosted on GitLab (the bank's server, `git.blp.com.ar`), write commit messages, merge request titles, descriptions and comments, release notes and new code comments **in Spanish**. In GitHub repos write them in English. A repo's own rules win.

## Sources and output: ask before every task

When the user asks for something from this directory, before doing any work, ask **which sources to use** and **where to put the output**, with the `AskUserQuestion` tool and in the user's language (Spanish by default). Then work only from the chosen sources and write only to the chosen output.

### 1. Build the source options fresh each time

The folders change, so list them at the moment of asking:

- **brain-tecro**: the `blp_brain` MCP (bank projects, meetings, systems, glossary).
- **Each folder in `repos/`**: one option per clone, including clones not yet listed under "Other Repos".
- **Each entry in `otras-fuentes/`**: one option per folder or loose file, except its `README.md`. If it holds nothing else, leave this group out.
- **Ninguna**: a general question unrelated to the work in this Home Repo. Answer from general knowledge; do not open repos, `otras-fuentes/` or the MCP.

### 2. Ask

- **Sources** (multi-select). If all options fit in one question (at most 4), ask one question. Otherwise split them into up to three multi-select questions: "General" (brain-tecro, Ninguna), "Repos" and "Otras fuentes". If a group has more than 4 entries, show the 4 most relevant to the request; the user can name the others through "Other".
- **Output** (single select, as the last question):
  - `generados/<YYYY-MM-DD>-<slug>/` (recommended whenever files are produced; `<slug>` is a short kebab-case name for the task).
  - Only in the chat (no files).
  - Inside the chosen repo: only when the task is to change that repo's code or its wiki. Follow that repo's rules.

### 3. Work within the choice

- Read only the chosen sources. If they lack what the task needs, say so and ask before using another source.
- Write every generated file (docs, diagrams, exports, scripts, drafts) to the chosen output only. Never write to `otras-fuentes/`: it is input, not output.
- End the answer with the sources used and the output path.

### When not to ask

- The message already names sources and output, e.g. `fuentes: brain, PRECA; salida: chat`. If it names only one of the two, ask only for the other.
- Follow-up messages of the same task: keep the earlier choice until the user changes it or starts a new task.
- Work on this Home Repo itself (its `AGENTS.md`, skills, docs, `.gitignore`).
- A skill that fixes its own sources (e.g. `grill-with-brain` uses the brain) keeps them; still ask for the output if it writes files and does not fix a location.
- Wiki tasks (`wiki-maintainer` agent): the output is always the knowledge base of the target repo. Ask only for the target repo and the sources, if they are not clear.
- `create-commit-message`, `create-pull-request` and `create-release-notes`: the source is the target repo and the output is the chat, or the commit or PR asked for. Ask only for the target repo, if it is not clear, and for what the skill itself asks.
- `discovery-tecro` skills: the output of a discovery project is always its folder `generados/<YYYY-MM-DD>-discovery-<cod>/` (created by `iniciar-discovery`, reused by the rest). Ask only for the sources, and for the project if it is not clear.

## Repo wikis

Each repo keeps its own wiki, inside that repo (`repos/<name>/wiki/`). The logic to feed and maintain it is shared and lives here, in the `wiki-maintainer` agent. This Home Repo has no wiki of its own.

- To ingest sources, record requirements or decisions, query or lint a repo's wiki, delegate to `wiki-maintainer`. Give it the target repo's path, the sources and the operation.
- The target repo's own convention wins. `blp-api-promociones` has its own wiki agent and `blp-api-prestamos` keeps consolidated files in `docs/` instead of a wiki; `wiki-maintainer` reads those rules and follows them.
- The agent cannot talk to the user. If it returns a question or a proposal, ask the user and resume the same agent with the answer.
- It leaves its changes uncommitted in the target repo. Commit there only when the user asks.

## Layout

| Path | Purpose |
|------|---------|
| `AGENTS.md` | This file: intro and pointers to the other repos. Claude Code (v2.1.277 or later) loads it directly, so there is no `CLAUDE.md`; do not add one, or a `CLAUDE.local.md`: by default either stops this file from loading. |
| `.claude/skills/` | Shared skills, one folder per skill with a `SKILL.md`. Currently: `grill-with-docs`, `grilling` and `domain-modeling` (copied from mattpocock/skills; the three must stay together), plus `grill-with-brain` and `brain-modeling` (our brain-backed variant, needs the `blp_brain` MCP; depends on `grilling`), and `grillme-blp` (interview for non-technical bank staff, producing a short survey or a BLP-methodology functional spec), and `excalidraw-diagram` (from coleam00/excalidraw-diagram-skill: generates Excalidraw diagrams; optional renderer needs `uv` + Playwright), and `create-commit-message`, `create-pull-request` and `create-release-notes` (for any repo in `repos/`; they take issue keys, reviewers and branches from the target repo or ask, and that repo's own rules win). See `docs/skills-sources.md`. Other skills live in each repo until they are promoted here. |
| `.claude/agents/` | Shared subagents, one file per agent. Currently: `wiki-maintainer` (see "Repo wikis"). |
| `plugins/` | Shared Claude Code plugins, one folder per plugin, listed in the marketplace `.claude-plugin/marketplace.json` (`home-repo`). Currently: `discovery-tecro` (discovery of a new TECRO-BLP project: kickoff, sources, doubts, scope, estimate, functional per MVP, Jira ticket drafts; entry point `/discovery-tecro:guia-discovery`). See `docs/skills-sources.md`. |
| `docs/` | Shared docs: coding standards, glossary, cross-repo decisions (ADRs). |
| `repos/` | Local clones of the repos below. Contents git-ignored (only its `README.md` is versioned). |
| `otras-fuentes/` | Transient input material that is not a repo: drafts, exports, notes, documents. Contents git-ignored (only its `README.md` is versioned). Read-only for agents. |
| `generados/` | Output of tasks, one folder per task (`<YYYY-MM-DD>-<slug>/`). Contents git-ignored (only its `README.md` is versioned). |

## Other Repos

Add one line per repo, in this format:

`<name> (<what it is>): <local path>. Clone from <remote> if missing.`

Past about 20 repos, group the pointers into one file per area under `docs/repos/` and point at those files instead.

- blp-api-template-spring-boot-3.5.16 (Spring Boot 3.5.16 / Java 21 API template with Spring Batch and DB2 for i; ships its own skills, agent and wiki): `./repos/blp-api-template-spring-boot-3.5.16`. Clone from https://github.com/tecro-dev/blp-api-template-spring-boot-3.5.16.git if missing. Read its `CLAUDE.md` first. It is a template: to start a new project, clone it under the new project's name and run its `/setup-project` skill, rather than editing the template in place. Default branch for work is `develop`.
- PRECA (Grails app, repo `Clientes` on the bank's GitLab): `./repos/Clientes`. Clone from http://git.blp.com.ar:8929/Grails/Clientes if missing. It has no `CLAUDE.md` / `AGENTS.md`. Default branch is `master`.
- SEPADIG (Spring Boot backend of the SEPADIG project, repo `blp-api-prestamos`, built from the API template above): `./repos/blp-api-prestamos`. Clone from https://github.com/tecro-dev/blp-api-prestamos.git if missing. Read its `CLAUDE.md` first. Default branch for work is `develop`.
- blp-api-promociones (Spring Boot batch/REST API for credit/debit-card promotions, with its own skills and wiki): `./repos/blp-api-promociones`. Clone from https://github.com/tecro-dev/blp-api-promociones.git if missing. Read its `CLAUDE.md` first. Default branch for work is `develop`.
