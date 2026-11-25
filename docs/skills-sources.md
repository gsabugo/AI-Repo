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

Artifacts these skills write into a repo: `GLOSSARY.md` (or `GLOSSARY-MAP.md` for multi-context repos) at the root, and ADRs under `docs/adr/`. They are created only when the first term or decision is settled.
