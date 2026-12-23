---
name: create-commit-message
description: 'Compose a commit message for any repo under repos/ or the Home Repo itself: Conventional Commits with the issue tag taken from the branch, or the convention the target repo declares. Never assumes an issue key: asks when it cannot be resolved. Triggers on: "write a commit message", "compose commit", "commit message for this change", "armá el mensaje de commit", "mensaje de commit", "commiteá esto".'
---

# Compose Commit Message

Compose a commit message for a change in **one target repo**. The output is the message. Create the commit only if the user asked to commit, and never push.

## 1. Resolve the target repo and its rules

1. Take the repo from the request or from the work in progress. If it is not clear, ask. Run every command against it: `git -C <target> …`, where `<target>` is its clone or worktree.
2. Read the commit rules in its `CLAUDE.md` / `AGENTS.md`, and its own `.claude/skills/create-commit-message/SKILL.md` if it has one. **Those rules win over this file**, including any check they require before composing. One exception: if they hardcode a single project prefix for issue keys, still look for keys of any project, as described below.
3. If it declares no convention, look at `git -C <target> log --no-merges --format=%s -15`:
   - The history follows a clear convention: use it.
   - It does not: ask whether to use the format below or the style of the history.

## 2. Resolve the issue tag

`{{issue-tag}}` is the whole key, e.g. `ABC-123`. **Never assume a project prefix**, not even the one the repo used before: one repo can carry keys from several Jira projects.

1. Use the key the user gave, if any.
2. Otherwise take it from the branch: `git -C <target> branch --show-current` (`feature/ABC-35-some-topic` → `ABC-35`).
3. If the branch has none, or a number that is not clearly a key, **ask**. Offer "no issue tag" as an option when the target's rules allow it.

Do not take the key from earlier commits: they may belong to another ticket. If the user's key and the branch's key differ, ask which one is right.

## 3. Compose

1. Read `git -C <target> diff --staged`. If nothing is staged, use the change summary the user gave, or the unstaged diff, and say which one you used.
2. Default format:

   ```
   <type>: <description> ({{issue-tag}})
   ```

3. Choose the type. When the target maps branch prefixes to types, follow that table. If the diff suggests a different type than the prefix, stop and ask.
4. Write the description (and the body, if any) **in Spanish if the target is hosted on GitLab, in English otherwise**, unless the target's own rules say something else. The bank's server (`git.blp.com.ar`) is GitLab. Keep it concise and imperative: "add group detail endpoint", not "added"; "agregar detalle de grupo", not "se agregó". The type stays as is: `feat: agregar detalle de grupo (ABC-35)`.
5. Check that the type and description match the actual diff. If it mixes unrelated changes, say so and suggest splitting it.

| Type | When to use |
|------|-------------|
| `feat` | New feature or capability |
| `fix` | Bug fix |
| `refactor` | Code change without behavior change |
| `test` | Adding or updating tests only |
| `docs` | Documentation only |
| `chore` | Build, config, tooling |

## Output

- One primary message, plus 1–2 alternatives only when the change is ambiguous.
- The target repo, the issue tag and where it came from (user, branch, or none).

## Constraints

- With the default format, `({{issue-tag}})` closes the subject line, with no scope. Leave it out only if the user confirmed there is no ticket.
- That tag is the only issue key in the message, body included. Automations may move every ticket they find mentioned. Describe other work in prose.
- Never invent a key or leave a placeholder.
- If the diff contains a credential or a `.env` file, stop and warn. Do not repeat the value.
