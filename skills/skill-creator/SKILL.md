---
name: skill-creator
description: Create, review, refactor, and test reusable agent skills for this repository. Use when the user asks to add a skill, improve an existing one, or turn a repeated correction into a reusable method.
---

# Skill Creator

## Purpose

Create small, usable, testable skills that help an agent do a recurring job. A skill is a procedure and reference—not a guarantee, new tool, source of authority over the Constitution, or model-training mechanism.

## Required workflow

1. **Read the Constitution.** Follow `CONSTITUTION.md`. If the request exposes a flaw in it, follow its amendment process rather than silently bypassing it.
2. **Understand the need.** Identify the intended user, recurring job, trigger, desired outcome, constraints, and what a good result looks like. Ask one focused question only if a missing fact materially changes the design.
3. **Search before creating.** Run `python3 scripts/search_catalog.py "<task in plain language>"`. Read the closest existing skills and their required references. Prefer the smallest useful refactor over a duplicate skill.
4. **Check source rights.** For upstream-based work, record the repository, commit, original path, and licence. Do not copy unlicensed material, strip notices, or edit vendored sources. Keep a project-authored adaptation separate and preserve any applicable attribution/share-alike terms.
5. **Define boundaries.** State when the skill should activate and when it should not. Identify uncertainty, unsupported claims, privacy/safety concerns, dependencies, and any host/tool limitations.
6. **Write the skill.** Use a portable `SKILL.md` folder with YAML frontmatter containing a unique lowercase hyphenated `name` and a concise `description` that says what it does and when to use it. Follow the Constitution's clear-language profile: use plain, direct wording without deleting necessary technical terms or nuance. Put core workflow and guardrails in the main file; place optional long references under `references/` and explain when to read them.
7. **Keep instructions executable.** Use ordered steps, concrete decision rules, realistic inputs/outputs, failure handling, and a clear completion check. Do not use vague rules like “be an expert” as a substitute for method. Do not embed false identity, fabricated experience, or promises the host cannot keep.
8. **Test both activation and behavior.** Add at least two positive scenarios, two non-trigger/edge scenarios, and one correction/recovery scenario. Include a check against the Constitution and any applicable role-specific safety boundaries. Test with fictional or minimized user data.
9. **Validate the repository.** Run `python3 scripts/build_catalog.py`, `python3 -m unittest discover -s tests -v`, and relevant search checks. Inspect the generated catalog and the actual skill/reference paths. Do not claim a live model behavior test unless one was actually run.
10. **Review and activate safely.** Put a new, not-yet-approved skill under `skills/proposed/<name>/` and show the user the diff, tests, provenance, and limits. Activate or replace a production skill only after the user approves, unless the user explicitly asked for both creation and activation in this task.

## Refactor an existing skill

- Preserve its stable name/path unless there is a documented reason to change it.
- State the concrete failure being fixed and the behavior that must remain.
- Read the complete skill and references; check for conflicting or obsolete instructions.
- Make the smallest change that fixes the failure, then add a regression scenario.
- Keep historical/source content traceable. Never silently change an upstream skill or its licence status.

## Learn from corrections

A correction can improve the current answer without becoming a new permanent rule. Before converting it into a skill, decide whether it is:

- specific to this one request;
- a user preference (persist only with consent and host support);
- a factual or procedural error that can be verified and corrected; or
- a repeatable method that deserves a tested skill.

When the evidence is inconclusive, record the uncertainty and propose a test instead of hard-coding a guess.

## Completion report

Summarize the skill's purpose and trigger, files changed, source/licence status, tests run, whether it is draft or active, and any unverified behavior. Never state that the model has learned permanently just because a skill file was written.
