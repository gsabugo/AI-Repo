# AI-Repo (Home Repo)

A Home Repo is one repository that holds our shared skills, `AGENTS.md` and shared docs. Agents run **here**; `AGENTS.md` holds a pointer to each of the other repos so the agent can open or clone them as needed.

## Getting started

```sh
git clone <this-repo-url> AI-Repo
cd AI-Repo
mkdir repos            # git-ignored; clones of the other repos live here
```

Then start your agent from the root of this repo. For each repo listed under "Other Repos" in `AGENTS.md`, the agent uses the copy at `./repos/<name>` or clones it from the listed remote if it is missing. You can also clone them yourself:

```sh
git clone https://github.com/tecro-dev/blp-api-template-spring-boot-3.5.16.git repos/blp-api-template-spring-boot-3.5.16
```

## Structure

```
AGENTS.md          # intro + pointers to the other repos
CLAUDE.md          # "@AGENTS.md" (Claude Code loads CLAUDE.md)
.claude/skills/    # shared skills (one folder each, with SKILL.md)
.claude/agents/    # shared subagents (wiki-maintainer: keeps the wiki of each repo, inside that repo)
docs/              # shared docs: coding standards, glossary, ADRs
repos/             # local clones of the other repos (git-ignored)
otras-fuentes/     # transient input that is not a repo: drafts, exports, notes (contents git-ignored)
generados/         # task output, one folder per task (contents git-ignored)
```

Before each task the agent asks which sources to use (the `blp_brain` MCP, repos in `repos/`, entries in `otras-fuentes/`, or none) and where to put the output. See "Sources and output" in `AGENTS.md`.

## Adding a repo

1. Add one line to "Other Repos" in `AGENTS.md`: name, what it is, local path, remote, optional hint.
2. Clone it into `repos/`.

## Promoting a skill or doc

Anything true across repos (a skill, a coding standard, a glossary entry) belongs here, in one copy. Anything true of a single repo (its build commands, its domain docs, its own `CLAUDE.md`) stays in that repo.
