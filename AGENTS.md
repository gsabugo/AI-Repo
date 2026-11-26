# Home Repo

This is the Home Repo: the one place that holds the shared skills, steering files and docs for our repos. Agents are started **here**, not inside a single repo. Each repo listed below keeps its own code, history, remote and issue tracker; this repo only points at them.

## How to work from here

- Repos live under `./repos/` (git-ignored). If a repo is missing at its path, clone it there from the remote listed below. If it is already there, work in it directly.
- Before changing a repo, read its own `CLAUDE.md` / `AGENTS.md`: those rules win for that repo's code. Rules in this file apply to cross-repo work.
- Each repo is cloned once. For feature work, use a git worktree inside that clone so several agents can work on the same repo at once.
- Never read or print secrets (`.env`, credentials, tokens) in any repo.
- Do not push, open PRs or touch remotes unless asked explicitly.

## Layout

| Path | Purpose |
|------|---------|
| `AGENTS.md` | This file: intro and pointers to the other repos. |
| `CLAUDE.md` | One-line pointer to this file (Claude Code loads `CLAUDE.md`). |
| `.claude/skills/` | Shared skills, one folder per skill with a `SKILL.md`. Currently: `grill-with-docs`, `grilling` and `domain-modeling` (copied from mattpocock/skills; the three must stay together), plus `grill-with-brain` and `brain-modeling` (our brain-backed variant, needs the `blp_brain` MCP; depends on `grilling`), and `grillme-blp` (interview for non-technical bank staff, producing a short survey or a BLP-methodology functional spec), and `excalidraw-diagram` (from coleam00/excalidraw-diagram-skill: generates Excalidraw diagrams; optional renderer needs `uv` + Playwright). See `docs/skills-sources.md`. Other skills live in each repo until they are promoted here. |
| `docs/` | Shared docs: coding standards, glossary, cross-repo decisions (ADRs). |
| `repos/` | Local clones of the repos below. Git-ignored. |

## Other Repos

Add one line per repo, in this format:

`<name> (<what it is>): <local path>. Clone from <remote> if missing.`

Past about 20 repos, group the pointers into one file per area under `docs/repos/` and point at those files instead.

- blp-api-template-spring-boot-3.5.16 (Spring Boot 3.5.16 / Java 21 API template with Spring Batch and DB2 for i; ships its own skills, agent and wiki): `./repos/blp-api-template-spring-boot-3.5.16`. Clone from https://github.com/tecro-dev/blp-api-template-spring-boot-3.5.16.git if missing. Read its `CLAUDE.md` first. It is a template: to start a new project, clone it under the new project's name and run its `/setup-project` skill, rather than editing the template in place. Default branch for work is `develop`.
- PRECA (Grails app, test copy; local only, no remote yet): `./repos/PRECA`. No remote: do not push or add one unless asked. Its `application.properties` is not versioned.
