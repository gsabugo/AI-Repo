---
name: brain-modeling
description: Sharpen a plan's domain language and decisions against the bank's brain (the blp_brain MCP: projects, meetings, systems, glossary). Use when discussing terminology or prior decisions of a bank project, or when running /grill-with-brain.
---

# Brain Modeling

The brain-backed counterpart of `domain-modeling`. Instead of reading and writing `GLOSSARY.md` and ADRs in the repo, this skill reads the bank's brain through the `blp_brain` MCP and uses it to challenge terms and prior decisions while the interview runs.

**The brain is read-only.** No tool changes it, so never claim a term or decision was "saved to the brain". Nothing is written to the repo either: this skill does not create `GLOSSARY.md` or `docs/adr/`.

## Tools

All four read the brain; use them, and nothing else, to establish what the brain says:

- `buscar`: keyword search over notes (projects, meetings, systems, glossary). Use it first. The search is by words: if a term does not turn up, retry with synonyms.
- `leer_nota`: read a note by its path, optionally one section (for example `Decisiones`).
- `proyecto`: summary, current state and dated decisions of a project.
- `novedades`: what entered the brain and when, optionally per project or since a date.

`enviar_feedback` is not a read tool: see "Feedback to the brain team" below.

## Rules for using the brain

- **Cite every fact** from the brain with its note path and the date of its source (the meeting, document or decision).
- **Latest date wins** when two fragments disagree. What is current for a project lives in `Estado` and `Decisiones` of its note (`30-proyectos/<project>/<project>.md`): read those with `leer_nota` before answering what was decided or where a project stands, because meeting fragments can be superseded.
- **If it is not in the brain, say so** ("no lo sé" / "not in the brain"). Never fill the gap with general knowledge and present it as the brain's content.
- Finding facts is your job: search the brain (and the codebase, when relevant) before asking the user anything those sources can answer.

## During the session

### Challenge against the brain's glossary

When the user uses a term, look it up with `buscar`. If the brain defines it differently, call it out immediately, with the note path and date: "The brain's glossary defines 'alta zonal' as X (path, date), but you seem to mean Y. Which is it?"

### Sharpen fuzzy language

When the user uses a vague or overloaded term, propose a precise canonical term, preferring the words the brain already uses.

### Check against prior decisions

Before asking the user to decide something, check whether the brain already records a decision on it (`proyecto`, then `leer_nota` on `Decisiones`). If so, state it with its date and ask whether it still holds, instead of re-asking the question from scratch. If the user's plan contradicts a recorded decision, surface the contradiction.

### Discuss concrete scenarios

Stress-test relationships between concepts with specific edge-case scenarios, as in `domain-modeling`.

### Cross-reference with code

When the user states how something works and a repo is in play, check whether the code agrees and surface contradictions.

## At the end of the session

The brain cannot be updated from here, so close with a short summary **in the conversation**, in three parts:

1. **Terms resolved**: each term with its agreed definition, marking which ones the brain already had, which are new, and which conflict with the brain.
2. **Decisions made**: each one in a line with its reason, marking which ones the brain already records and which are new. Only list as "worth an ADR-style record" the ones that are hard to reverse, surprising without context and a real trade-off.
3. **Open points**: anything left unresolved or the brain could not answer.

Say plainly that none of this is saved anywhere yet: if the user wants it kept, they decide where it goes (for example by passing the conversation to `to-spec`, if available).

## Feedback to the brain team

`enviar_feedback` sends a comment to the team that maintains the brain. It is outward-facing, so:

- Offer it, never send it unprompted: say what you would send and wait for the user's go-ahead.
- Offer it when (a) the brain lacked the answer after searching (`falta_informacion`), (b) a note looks wrong, outdated or contradicts another (`nota_incorrecta`), or (c) a tool result was confusing (`herramienta`).
- One call per case, not one per search. Say in plain words what the user was looking for and what you tried.
- Include no personal data about the bank's clients (names, documents, accounts).
