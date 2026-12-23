---
name: create-release-notes
description: 'Compose the release notes for a release of any repo under repos/, from the commits really present in the branch being released, grouped by Conventional Commits type. Resolves branches, tags, environments and issue keys from the target repo and asks for the version. Does not publish. Triggers on: "release notes", "notas de la release", "armá el changelog", "release note para testing/main", "qué entra en la próxima release".'
---

# Compose Release Notes

Write the release notes for **one target repo**, from the commits in the branch being released.

The output is the **text**. Do not create tags or publish the release: publishing may trigger a deployment, so it stays a human action.

## 1. Resolve the target repo and its rules

1. Take the repo from the request. If it is not clear, ask. Run every command against it: `git -C <target> …`.
2. Read the release rules in its `CLAUDE.md` / `AGENTS.md`, and its own `.claude/skills/create-release-notes/SKILL.md` if it has one. **Those rules win over this file.** One exception: if they hardcode a single project prefix for issue keys, still look for keys of any project, as described below.
3. Find what publishing would do: look in `.github/workflows/` or `.gitlab-ci.yml` for jobs triggered by a release or a tag, and how they turn the branch into an environment. If a branch matches no environment, **warn before continuing**. If there is no such job, say that the environment is unknown.

## 2. Ask first (blocking)

1. **Release branch**: offer the target's long-lived branches, with the environment each one deploys to, if known.
2. **New version**: the team assigns it. Show the previous tag and the tag style used on that branch (`vX.Y.Z`, `-RC`, `-alpha`…) so the choice is informed. Do not take it from the build file unless the target's rules say so.

Do not ask for the previous tag: resolve it and state it.

## 3. Steps

1. **Resolve the previous tag**, the one reachable from the release branch:

   ```
   git -C <target> fetch origin --tags
   git -C <target> describe --tags --abbrev=0 origin/<release-branch>
   ```

   Do not assume the newest tag is the right one: release lines can carry separate version histories. If the user names a tag, check it, and if it is not an ancestor say so and use the one `describe` returned:

   ```
   git -C <target> merge-base --is-ancestor <tag> origin/<release-branch> && echo ancestor || echo NOT-ancestor
   ```

   If no tag is reachable, ask for the starting point.

2. **Collect the commits in range**:

   ```
   git -C <target> log --oneline <previous-tag>..origin/<release-branch> --no-merges
   ```

3. **Verify what the user hands you.** If they give a draft or a list of PRs, check that each one is in that range. Report and leave out what is not there.

4. **Group by commit type**, in this order, leaving out empty sections:

   | Commit type | Section heading |
   |---|---|
   | `feat` | `## ⭐ Features` |
   | `fix` | `## 🐞 Bugs` |
   | `refactor` | `## ♻️ Refactors` |
   | `test` | `## ✅ Tests` |
   | `docs` | `## 📖 Docs` |
   | `chore` | `## 🔧 Chore` |

   Classify by the prefix, not by perceived impact. `build:` and `ci:` go in Chore, `bug:` in Bugs. List any other prefix, or commits with none, and ask where they go. If the repo does not use Conventional Commits, propose a grouping from the diffs and have the user confirm it.

5. **One bullet per functional change**, not per commit: commits of the same ticket become one line about the outcome. Drop the type prefix and keep the issue tag exactly as the commits carry it, whatever its project. Never add a tag to a commit that has none.

6. **Close with the comparison link**, built from the `origin` remote (without credentials):
   - GitHub: `**Full Changelog**: https://<host>/<owner>/<repo>/compare/<previous-tag>...<new-tag>`
   - GitLab: `**Full Changelog**: <project-url>/-/compare/<previous-tag>...<new-tag>`

## Output shape

```markdown
## ⭐ Features
* add optional `eventDate` override to the calculation endpoint (ABC-440)

## 🐞 Bugs
* compute the accreditation date from `processDate` (ABC-439)

**Full Changelog**: https://<host>/<owner>/<repo>/compare/v2.2.6...v2.2.7
```

With the notes, report the release branch and the environment it deploys to, the previous tag, the number of commits in range, and any discrepancy.

## Conventions

- Written **in Spanish if the target is hosted on GitLab, in English otherwise**, unless the target's own rules say something else. The bank's server (`git.blp.com.ar`) is GitLab. The section headings stay as they are.
- Imperative, about the outcome and not the implementation. Identifiers in backticks.
- Do not renumber versions across release lines: point out the divergence and let the team decide.
- On Git Bash for Windows, prefix `git show <ref>:<path>` with `MSYS_NO_PATHCONV=1`.
