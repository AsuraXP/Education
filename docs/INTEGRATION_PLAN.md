# All-source integration plan and status

**Goal:** make the skill and role material from the seven linked repositories available in one searchable workspace library, while loading only relevant modules for a request.

The initial source import was completed from the pinned revisions recorded in [`sources/upstream/SOURCES.md`](../sources/upstream/SOURCES.md) and [`sources/upstream/sources.json`](../sources/upstream/sources.json). The catalog is a point-in-time inventory from 29 November 2026; upstream repositories can change.

## Sources and imported material

| Source | Imported inventory | Kind of material | Licence/provenance |
|---|---:|---|---|
| [GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills) | 165 `SKILL.md` files | Teaching, learning, curriculum, assessment, AI literacy, student study | CC BY-SA 4.0. Original tree and licence preserved. Any adapted material must retain attribution and share-alike terms. |
| [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | 284 indexed role cards; source category files preserved | Business, design, engineering, marketing, research, support, and other specialist role cards | MIT. Source licence preserved. Persona language remains source material, not the assistant's identity. |
| [anthropics/skills](https://github.com/anthropics/skills) | 18 licensed `SKILL.md` folders imported; one skill link-only | Document, creative, development, and other demonstrated task skills | The 18 copied folders each include their Apache-2.0 `LICENSE.txt`. `doc-coauthoring` has no per-skill licence file in the checked source and is linked, not copied. The upstream template is also not redistributed. |
| [obra/superpowers](https://github.com/obra/superpowers) | 15 `SKILL.md` files | Software-development process and workflows | MIT. Source licence preserved. |
| [morluto/rea](https://github.com/morluto/rea) | 5 unique `SKILL.md` files | Reverse engineering, analysis, testing, and tool workflows | MIT. Source licence and third-party notices preserved; this does not bundle REA's full application/toolchain. |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 39 `SKILL.md` files | Software engineering, codebase work, research, delivery workflows | MIT. Source licence preserved. |
| [dietrichgebert/ponytail](https://github.com/dietrichgebert/ponytail) | 6 unique `SKILL.md` files | Conservative engineering, review, audit, technical debt | MIT. Source licence preserved; duplicate platform exports were not copied. |

**Locally searchable total:** 248 distinct upstream `SKILL.md` files plus 284 indexed Agency Agents role cards. This includes full role-category Markdown and referenced local resources where included by the source selection, not a blind copy of every repository's build system, test fixture, binary, application source, or duplicated platform export. Anthropic's unlicensed `doc-coauthoring` source remains an upstream link rather than a vendored copy.

## Integration design

1. **One small core, many optional packs.** Keep the universal router and shared privacy/agency boundaries available; activate only relevant role and task modules.
2. **Preserve upstream originals.** Vendored source content remains under `sources/upstream/` with repository URL, pinned commit, original path, and licence. Do not silently rewrite a source persona or claim its method is validated.
3. **Adapt separately.** If content must be converted to portable Agent Skills format, generate an attributed derivative and retain its source link and applicable licence. The current catalog points to originals; it does not falsely certify every source as compatible with every host.
4. **Resolve overlap by routing, not flattening.** Several sources cover code review, planning, testing, and specialist work. Keep different methods distinct; choose the best-fit module or explain a conflict.
5. **Keep safety scope-specific.** A friendly tone is not a claim of human friendship. Education skills do not replace educators; caregiver guidance does not become diagnosis or safeguarding adjudication; software skills should only guide software work.
6. **Test activation and boundaries.** Validate file format separately from response quality. Test ordinary cases, role switching, conflicts, privacy, uncertainty, and hand-off behavior.
7. **Export per host.** Compatible agents can install skill folders; other hosts may need custom instructions/manual context. A repository cannot force every product to discover or obey the same modules.

## Build status

- [x] Create five original personal-support role modules.
- [x] Create a universal intent router at `skills/universal-agent/SKILL.md`.
- [x] Import licensed/upstream skill and role material into attributed source packs; keep non-redistributable material as links.
- [x] Record pinned upstream revisions and licence scope.
- [x] Generate a searchable catalog and local search command.
- [x] Add repository-level agent-use guidance that tells an agent how to route and protects against persona impersonation/tool overclaims.
- [x] Add an iterative understand/act/check/correct loop and a guarded, user-approved skill-growth process.
- [x] Add a project Constitution with a versioned amendment path and a Skill Creator workflow beneath it.
- [x] Add an ASD-STE100-inspired clarity default with creative, conversational, multilingual, and compliance-verification boundaries.
- [x] Add catalog tests and manual agent-behavior acceptance scenarios.
- [x] Add clean-checkout release packaging with a checksum manifest and workspace installation guide.
- [ ] Run the scenarios on a live skill-enabled host and produce native per-platform plugin installers.

## Important interpretation

“Every role available” means all locally included roles can be searched and activated when relevant—not that all roles are active in every conversation. That would create conflicts, increase context use, and encourage false roleplay. If a request needs more than one capability, the router can use a small sequence of modules.
