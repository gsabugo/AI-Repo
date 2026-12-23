---
name: create-pull-request
description: 'Open a pull request (GitHub) or merge request (GitLab) for any repo under repos/, following that repo''s template and rules and scoped to the commits it delivers. Resolves the repo, issue keys, reviewers and Jira data from the target repo and asks for what is missing: nothing is predefined. Triggers on: "create a PR", "open a pull request", "raise a PR for this branch", "abrí un PR", "abrir un PR", "crear un PR", "hacer un PR", "subir un PR", "mandar un PR", "crear un merge request", "abrí un MR".'
---

# Create Pull Request

Open a pull request for a source branch of **one target repo**. "PR" below also means a GitLab merge request.

## 1. Resolve the target repo and its rules

1. Take the repo from the request or from the work in progress. If it is not clear, ask. Run every command against it: `git -C <target> …`, where `<target>` is its clone or worktree.
2. Read the PR rules in its `CLAUDE.md` / `AGENTS.md`, and its own `.claude/skills/create-pull-request/SKILL.md` if it has one. **Those rules win over this file**: its fixed defaults, questions, reviewers and Jira steps. One exception: if they hardcode a single project prefix for issue keys, still look for keys of any project, as described below.
3. Resolve the rest from the repo, never from memory or from another repo:

| Value | Where it comes from |
|---|---|
| Host, owner and name | `git -C <target> remote get-url origin` (do not print credentials embedded in the URL) |
| Default base branch | The target's rules, else the Home Repo's `AGENTS.md`, else `origin/HEAD`. Always confirmed by the user |
| Body template | `.github/pull_request_template.md`, or `.gitlab/merge_request_templates/` |
| Possible reviewers | The template, `CODEOWNERS`, the target's rules |
| Issue key | Section 3 |
| Jira site and review status | The target's rules or its template. The status is checked against the issue's real transitions |

If a value is missing or is still a placeholder (`<reviewer-1>`, `JIRA-XXXX`), ask. Never fill it with a value from another repo.

## 2. Ask first (blocking)

Ask in one batch, giving the values you found as options. Skip what the user already answered, what the target's rules fix, and what does not apply.

1. **Draft**: yes or no.
2. **Base branch**.
3. **Reviewer**, and any extra people to mention in the template.
4. **Assignee**.
5. **Jira**: move the issue to the review status? If yes, who is it assigned to there? Only when there is an issue key.
6. **Automated review**: only if the target uses one (e.g. a `@codex review` comment). In repos where it depends on the draft answer, ask it afterwards.

If the issue key could not be resolved, ask for it in the same batch.

## 3. Classify the PR and find what it delivers

Run `git -C <target> fetch origin` first and compare against `origin/<base>`.

| Type | How to recognize it | Commits it delivers | Issue keys |
|---|---|---|---|
| **Feature** | The branch name carries a key (`feature/ABC-392`) | Those in range tagged with that key | That key |
| **Trunk to trunk** | Both sides are long-lived branches (`develop` → `testing`) | Every commit in range | All those in the range |
| **Untagged branch** | Any other branch | Every commit in range | Those in the range, if any |

```
git -C <target> log --oneline origin/<base>..<source> --no-merges                        # every commit
git -C <target> log --oneline origin/<base>..<source> --no-merges --grep "<issue-tag>"   # feature PR
git -C <target> log origin/<base>..<source> --no-merges --format=%s | grep -oE '\b[A-Z][A-Z0-9]+-[0-9]+\b' | sort -u
```

- The last command matches any project prefix, since a range can mix several. Drop matches that are not issue keys (`UTF-8`, `SHA-256`) and ask if in doubt.
- Read the diffs of those commits (`git show <sha>`). On a feature PR the full range may include earlier chained PRs: **describe only this branch's own changes**.
- A feature PR whose commits do not carry the branch's key: show them and ask which ones belong.
- If the range has no key, say so and leave out the Jira line. Do not invent one.

## 4. Issue keys: only what the PR delivers

**An issue key anywhere in the title or body may close that issue on merge.** Some of our repos have a Jira Automation rule that moves every key it finds to Done and ignores the wording around it: tickets listed as "out of scope" were closed that way with no code written. Treat every repo as if it had the rule.

- Write only the keys from section 3. On trunk-to-trunk and untagged PRs write **all** of them: a missing one is a delivered ticket that stays open.
- Never write the key of a related, blocked or follow-up ticket, nor its URL. Use a Jira issue link, the ticket's title in prose, or the number of its PR.

## 5. Write the title and body

**Title**
- *Feature*: the branch's own commit subject. If there are several commits, summarize them in the same format, with the key.
- *Trunk to trunk*: `Merge <source> into <base>` (on GitLab, `Merge de <source> a <base>`), with no key.
- *Untagged*: as in a feature PR, keeping the key the subject carries. With several keys, leave them to the body.

**Language**: title, body and every comment posted on the PR go **in Spanish if the target is hosted on GitLab, in English otherwise**, unless the target's own rules say something else. The bank's server (`git.blp.com.ar`) is GitLab. Commit types and the template's own headers are not translated.

**Body**: follow the target's template exactly, keeping its headers. If it has none, use these sections (with their headers in Spanish on GitLab):

- **Description**: what it does, with a short list of concrete changes.
- **Type of Change**: the boxes that match the commits.
- **What Problem Does This Solve?**: business context and the Jira reference, one link per key.
- **How Has This Been Tested?**: only what was really run or is covered by tests. Ask if you do not know.
- **Additional Considerations**: contract, database and configuration impacts; dependencies; and, if the diff includes other branches' commits, a note saying so.
- **Suggested Reviewers**: the people chosen.

Follow the target's rule on tool attribution in the body, if it has one.

## 6. Create it

1. Check that the branch is pushed and in sync with `origin`. If it is not, ask before pushing. Never force-push.
2. Check that there is no open PR for the branch already. If there is, say so and offer to update it.
3. **Show the title, body, base, reviewers and Jira changes, and wait for the user's approval.**
4. Create it with what is available for that host: the GitHub or GitLab MCP server, or the `gh` / `glab` CLI. If there is none, do not improvise with tokens: give the user the title and body ready to paste, and the link to open the PR by hand:
   - GitHub: `https://<host>/<owner>/<repo>/compare/<base>...<source>?expand=1`
   - GitLab: `<project-url>/-/merge_requests/new?merge_request[source_branch]=<source>&merge_request[target_branch]=<base>`
5. Set reviewers and assignee as answered.
6. **Labels**: infer them from the commit types and apply only labels that already exist in the repo.
7. Add the automated review comment, if chosen.
8. **Jira**, if chosen: read the issue's available transitions, apply the one that leads to the review status, then set the assignee. On a trunk-to-trunk PR move nothing: those issues moved with their own PRs.

## 7. Report

The PR's URL and number, and each action as done, skipped or failed: labels, reviewers, assignee, automated review, Jira. If the PR was not created, say so first.

Never merge or approve the PR.
