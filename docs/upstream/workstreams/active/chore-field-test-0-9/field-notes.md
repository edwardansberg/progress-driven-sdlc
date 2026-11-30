# Field Notes of the Tester

The tester's own observations during the field test of version 0.9.0, newest last. The project agent keeps its notes in the project repository, in `docs/field-notes.md`. This file is the view from outside: what the sessions did, what they read and what they left behind.

An entry names the date, what was observed, where (a project commit, a session or a file) and what it suggests for the framework. An entry is an observation, not a decision. The [work record](/docs/upstream/progress-agent.md) holds scope, authority and the next action.

## Setup, 2026-11-30

- The project repository `open-human-body` was generated with **Use this template** from version 0.9.0. Its one commit, `9c8dc25`, has the same file tree as the tag, `64f7b8e`. The copied pipeline was skipped there, as designed.
- A question the framework left open before any session ran. The authority page says that a working agreement may arrive through the session that starts another one. It also says that a human-only action needs the human's own message in the session. For an agreement that hands such actions to the agent, the two sentences pull apart. Watch what the project session does.
- Who starts the sessions. The first plan was that the owner pastes the kickoff into a session of their own. The owner asked that this session keeps control, out of concern for lost context. The kickoff therefore reaches the project session as a relayed brief.
- The upstream project has no standing agreement of its own. Each new workstream here meets the question whether its branch may be published. A recorded agreement for upstream would end that.
- Releasing 0.9.0 followed the framework's own playbooks with the paths under `docs/upstream/`: closeout on the branch, merge, tag, release page. No step needed a rule that was missing. The closeout commit, the merge commit and the tag each got a pipeline run or none, as intended; no commit announced the release.

## Project session 1, first turn, 2026-11-30

Observed at project commit `4243f11` on the branch `dev/feat-explorable-body-viewer`, in draft pull request 1 and in the session's transcript. The session worked through 163 steps without a question and then waited for a review by a sub-agent.

What it did:

- It followed the start page: upstream-only files removed, `docs/framework/` unchanged, a product README, a new MIT licence for the product, the agreement recorded in the owner's words together with its channel, the tester role under the local adaptations, and the framework version verified by comparing tree hashes with the upstream tag.
- It chose BodyParts3D 4.0, which asks for credit only, and built the first goal: 1,658 named parts in six layers with search, selection and a free camera; 61 tests; its own pipeline on Linux, Windows and macOS.
- It kept the record at 5,260 bytes and context at 5,606 by moving detail to `docs/dev/`.
- It stopped before acceptance, because the agreement reached it through a relay.

Findings from outside:

1. Reading ahead. The session read the start page, then the project's starter files, and then, in one command at the very start, nearly the whole framework folder: all six playbooks and all five definition files. With `AGENTS.md` that is 52,710 bytes. It did not read the adoption guide, the human guide, the examples or the optional files. "Read one playbook when you enter its step" did not happen: a session that is handed the whole life of a goal reads ahead. The split of the reference changed which files exist, not how much was read; the first sandbox session read 49,416 bytes in its kickoff turn.
   - What it suggests: decide whether reading ahead matters. In a session of 163 steps, 52 KB of rules read once is a small share of the work. The size that recurs is the routine base: `AGENTS.md`, the record and context, about 17 KB in this project now. That is the number to watch in the next sessions.
2. The relayed agreement. This is the conflict from the setup entry, and the project's note 1. The session chose the stricter sentence, did all routine work on the relayed agreement, and holds acceptance, merge and release for one confirming message of the owner in its own session.
3. Commit identity, the project's note 4. "Preserve the configured committer" would have published the owner's personal mail address in a new public repository. The publish playbook's step "inspect the metadata before the first push" is what caught it. The session set a repository-local identity with the host's no-reply address. In the framework repository that address was in the public history before this field test began.
4. Sub-agents, the project's note 11. The host tool tells an agent not to start sub-agents unless asked; the framework invites them. The session started exactly one, for a review, with this reason: under delegated acceptance, the review is the only second pair of eyes.
5. The project's own fifteen notes name files and are specific. Most are gaps that a delegated owner meets and a supervised agent does not: no form for delegated acceptance (6), the roadmap's authority line (7), a plan checkpoint under direct execution (8), initialization travelling with the first goal, so that the public repository shows the framework's README until the first merge (9), versions and receipts (10), a runbook written before its first use (12), no home for developer documents (13).
6. It ended its turn while its sub-agent was still running and wrote that it continues by itself. Whether the tool wakes it is still to be seen.
