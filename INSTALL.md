# Install and use

## Arena Agent Mode (recommended for this repository)

Open or clone this repository as the agent's workspace. Keep the full folder available; the router needs `catalog/`, `sources/upstream/`, and `scripts/` to search the imported library. Then ask for help in plain language, for example:

- “Teach me fractions with a quick practice check.”
- “Listen first, then help me plan tomorrow.”
- “Find a specialist role for reviewing this project brief.”

The repository's `AGENTS.md` tells compatible coding agents to read the Constitution, choose a role, search the catalog, and check their work. The agent can only use tools that its host provides.

## Other coding agents

Clone/open the repository as the project workspace in an agent that reads `AGENTS.md` (or the host's equivalent project-instructions file). Keep the whole repository in that workspace. A skill loader that receives only `skills/universal-agent/` will **not** have the vendored library unless it can also read the repository paths.

A portable workspace archive can be created from a clean checkout:

```bash
python3 scripts/build_release.py
```

This writes `dist/education-universal-agent.zip`. You can unzip it and open the resulting project folder in a compatible coding agent. To package local uncommitted work for testing only, pass `--allow-dirty`; do not use that option for a release.

There is no universal command that makes every chat product install or obey the same skills. Check the target host's project-instructions and skill-discovery rules.

## Verify

```bash
python3 scripts/build_catalog.py
python3 -m unittest discover -s tests -v
python3 scripts/search_catalog.py "your task in plain language"
```
