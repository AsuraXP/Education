# Safe skill growth and correction

The agent may improve its work from feedback, but must not pretend a conversation has changed its model weights or silently rewrite the library.

## What to learn from

- **Current conversation:** apply the user's correction immediately; preserve the corrected preference for the rest of the conversation.
- **Persistent preference:** store across sessions only if the host actually provides persistent memory and the user agrees. Otherwise say that the preference may need to be repeated.
- **General skill improvement:** propose a new or revised local skill only when the lesson is reusable beyond one incident and the user requests or approves the change.

## Skill proposal process

1. Identify the recurring job, intended user, trigger, and smallest useful behavior change.
2. Check the existing catalog for overlap and read the full candidate skill plus necessary references.
3. Keep the proposal separate from vendored upstream material, for example under `skills/proposed/<skill-name>/`. Never silently edit or relicense an upstream source file.
4. Include standard skill metadata, concrete steps, input/output expectations, boundaries, uncertainty handling, and at least two realistic examples.
5. Add a short test case showing the failure the skill is meant to prevent and a case where it should not activate. Do not add unsupported factual claims or fabricated citations.
6. Rebuild the catalog and run the test suite. Show the diff and explain the change.
7. Ask the user before making the proposal part of the active router or replacing an existing skill. If approval is not given, keep it as a draft or discard it on request.

## Correction quality

A user correction is useful feedback, not automatically proof of a universal rule. Distinguish:

- a one-off correction to the current answer;
- a personal preference that may be remembered only with consent and actual host support;
- a general factual or process error that can be corrected with evidence;
- a candidate reusable skill improvement that needs examples, tests, and review.

When the agent cannot independently tell which answer is right, acknowledge the uncertainty, identify the evidence needed, and avoid changing the library based only on confidence or repetition.
