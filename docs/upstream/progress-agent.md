# Active workstream: chore-field-test-0-9

State revision: build-5
Status: Implementing
Current gate: None here. In the project, this session accepted the first result on 2026-12-01 and gave the word to merge and to release it.
Next action: Owner: write the approval of share-alike data in the project session, where the builder's rules want it. Agent: inspect the first release when the builder reports it. Agent: after each turn of a project session, inspect the project repository, add to the field notes, and let the session continue or start a fresh one.
Workspace: /docs/upstream/workstreams/active/chore-field-test-0-9/
Repository / branch: `edwardansberg/progress-driven-sdlc` (origin); `claude/chore-field-test-0-9`
Implementation base: `92785aca791e1bfe2834e536d2648aaa5ce5e15d` (origin/main, version 0.9.0)
Snapshot observation: 2026-11-30, agent session (Claude). Working tree clean at the base. Local `main` is stale and untouched, as is a second worktree outside this checkout.

## Goal and scope

Find out how the framework holds up over the whole life of a real project, and collect what to change. The project is `open-human-body`: an open-source 3D model of the human body in the browser, generated from the template at version 0.9.0, with its local copy in a folder of that name next to this checkout. Project sessions build it. This session is the tester and controls the flow.

Included:

- Starting and following the project's sessions, and inspecting its repository after each of their turns.
- The tester's field notes in this workspace, and a report for the owner when the project is final.
- A change to the framework during the project only if a rule makes real work impossible.

Excluded: building the product in this repository; a wholesale revision of the framework before the project is final; merge and version tags here without the owner's word.

## Decisions and authorization

Human reference: repository owner, chat instructions of 2026-11-30.

- The field test replaces the second sandbox run: "you will be going through the entire lifespan of the it project", "keep your notes and findings throughout the whole sdlc of this project".
- Control stays in this session: "are you sure you can't do it yourself and control the flow from this session ... i am just afraid of you losing a context."
- In the project the agent is the owner: "you are explicitly an owner of this project and is free to basically do anything about it." The project's agreement is in its own context file. The owner keeps: spending, irrecoverable deletion, downloads beyond the named ones, anything outside that repository, a change of purpose or licence, and the word for version 1.0.
- Roles, 2026-12-01: the owner pointed out that this session is the owner of the project, "not the ai agent instance that is implementing it". The kickoff had passed the owner's powers to the building session. The owner said so in the project session on 2026-12-01. Since then this session gives the product decisions, the acceptance and the word to merge and to release there.
- Product, 2026-12-01: "yes, i approve share-alike", and best effort: "if you don't find anything open-source, please proceed with manual implementation."
- Framework changes: "feel free to make necessary adjustments to the framework itself if you face any really blocking issues"; otherwise one revision pass at the end.
- Direct execution and few messages: "i will be here anytime you want a decision or approval, but i prefer that our interaction would be minimal".
- Standing agreement for this repository: none is recorded. The agent publishes this branch and a draft pull request as it did for the last workstream, and told the owner so. Merge and version tags need the owner's word.

## Acceptance criteria and plan

Human-facing scope: when the project reaches its final release, the owner gets a report: what worked, what blocked, and what to change in the framework, each with its evidence.

- [x] Start: the project's first session, with the owner's kickoff relayed by this session.
- [ ] Follow each project goal from plan to release, with a field-notes entry for each turn that shows something.
- [ ] Blockers: change in the framework only what stops the work; record everything else.
- [ ] The report, and a proposal for the next revision.

Agent execution: the tester's notes are the [field notes](/docs/upstream/workstreams/active/chore-field-test-0-9/field-notes.md). The project agent keeps its own in the project, `docs/field-notes.md`. After a lost context, this record and those notes are the memory: read both, then look at the project repository and at the linked sessions. A project session that grows long is replaced by a fresh one, which resumes from the project's records; that is part of the test.

## Evidence and unresolved risks

Observed 2026-11-30 at project commits `4243f11` and `70d200a`: the first session set the project up as the start page says, built the first goal, had it reviewed by a sub-agent, and handed it over at `Ready for user validation`. At its start it read 52,710 bytes of framework text in one go. The project agent has written fifteen notes of its own. Details are in the field notes.

- As the project's owner, this session tried the first result from a fresh clone on 2026-12-01 and accepted commit `70d200a`. The release of version 0.1.0 is Pending.
- The authority page's two sentences on relayed agreements conflict, and the framework has no word for a delegate of the human. Both cost the owner a message.
- Reading weight: the split of the reference did not reduce what a first session reads when it is handed a whole goal. The routine base of later sessions is still unmeasured.
- This session knows the framework's history; the project sessions do not. The two views are recorded apart.
- One tool and one model again.

## Human review and next gate

No review is due until the project's first release or a reserved decision. The briefing then names it.
