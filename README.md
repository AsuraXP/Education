# Education Universal Agent Skills

This repository is a **single, searchable skill library** intended to let an agent choose useful teaching, learning, companionship, caregiver, planning, business, creative, and software-work modules from one workspace.

The entry point is [`skills/universal-agent/SKILL.md`](skills/universal-agent/SKILL.md). For each request, the agent selects a primary role, searches the local catalog, reads the best-matching source skill(s), works toward the user's requested outcome, checks the result, and corrects detected errors before responding. The personal-support starter is in [`skills/personal-companion/`](skills/personal-companion/).

## What is integrated

The linked public sources are vendored in [`sources/upstream/`](sources/upstream/) with their source paths and licence notices preserved. The generated catalog contains **248 distinct upstream `SKILL.md` files and 284 Agency Agents role cards**, plus this project's universal router. For Anthropic's skills repository, the individually licensed skill folders are included; `doc-coauthoring` is linked rather than copied because it has no per-skill licence file in the checked source. See [`sources/upstream/SOURCES.md`](sources/upstream/SOURCES.md) and [`sources/upstream/anthropic-skills/EXCLUDED_UNLICENSED.md`](sources/upstream/anthropic-skills/EXCLUDED_UNLICENSED.md) for provenance and licence handling.

The material comes from seven projects: Education Agent Skills, Agency Agents, Anthropic Skills, Superpowers, REA, Matt Pocock's skills, and Ponytail. These projects do different jobs. Their skills remain distinct modules rather than being flattened into one contradictory prompt. Original content is retained as source material; the universal router does not claim every upstream method is validated or appropriate for every user.

## Constitution and skill creation

[`CONSTITUTION.md`](CONSTITUTION.md) is the project-wide rulebook for role selection, truthfulness, safety, iteration, and learning. It is a strong default—not a claim of perfection. If a flaw is identified, the agent should gather evidence, propose a minimal correction with a regression test, and follow the documented amendment process. Host-level rules and safety limits still take priority.

Use [`skills/skill-creator/SKILL.md`](skills/skill-creator/SKILL.md) to create, test, or refactor skills. It checks for overlap and provenance, tests both when a skill should and should not activate, and keeps new work in draft until approved. The Constitution also sets an **ASD-STE100-inspired clarity default** for factual, instructional, and learning content, with exceptions for creative work, natural conversation, and other languages. It does not claim strict STE compliance; ASD-STE100 is a controlled standard for technical documentation ([official site](https://www.asd-ste100.org/)). The Constitution's amendment history is in [`docs/CONSTITUTION_CHANGELOG.md`](docs/CONSTITUTION_CHANGELOG.md).

## Use it with Arena Agent Mode

When this repository is available in the workspace, ask the agent naturally—for example, “Use the education skills to help me plan a lesson,” or “Listen first, then help me make a plan.” The agent can search the catalog, read the matching source file, and use the tools exposed in that session. The root [`AGENTS.md`](AGENTS.md) describes this workflow. See [`INSTALL.md`](INSTALL.md) for workspace setup and release-bundle instructions.

To find modules directly:

```bash
python3 scripts/search_catalog.py "Year 9 science lesson plan"
python3 scripts/search_catalog.py "code review" --source mattpocock-skills
```

The output names the file to read. The source skill itself is guidance; it does not grant the host new browser, filesystem, connector, or execution capabilities. Feedback is applied immediately in the current conversation. Across sessions, learning is possible only if the host supplies memory or the user approves a change to this repository; the model does not retrain its own weights. Proposed reusable skills are kept separate from upstream files and require review before becoming active. See [`skills/universal-agent/references/SKILL_GROWTH.md`](skills/universal-agent/references/SKILL_GROWTH.md).

## Use it in another agent

For the full library, the agent needs access to this repository as its workspace (or to an exported bundle built from it) and must be able to read files. A compatible agent can also install `skills/universal-agent/` as its entry skill and keep the repository available for catalog search. An agent without skill discovery can use the router and selected module as custom instructions or pasted context.

There is no universal “clone and auto-install” command that works in every product. Each agent decides how it discovers skills, whether it can run the local search script, and which tools it exposes. The router is portable; runtime integration is host-dependent.

## Project checks

Rebuild the catalog after changing vendored sources:

```bash
python3 scripts/build_catalog.py
```

Check a search:

```bash
python3 scripts/search_catalog.py "spaced retrieval practice"
```

Provenance and scope notes: [`docs/INTEGRATION_PLAN.md`](docs/INTEGRATION_PLAN.md), [`sources/upstream/SOURCES.md`](sources/upstream/SOURCES.md), and [`catalog/README.md`](catalog/README.md).

## Limits and safety

“Universal” means the agent can search and select from many modules; it does **not** mean every skill is active at once, every tool exists in every host, or generated outputs are automatically correct. Upstream role cards may use fictional first-person persona language: the agent must not claim their made-up human experience, credentials, memories, or emotions as its own. Follow the user's intent, use judgment, protect privacy, and seek qualified local help for high-stakes health, legal, financial, or safeguarding issues. Always review education outputs against the learner, local curriculum, language, and context.
