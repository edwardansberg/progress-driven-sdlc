# Active workstream: chore-field-test-0-9

State revision: build-10
Status: Implementing
Current gate: None here. In the project, the builder works on a second pass at the complete body; movement is postponed.
Next action: Agent: after each turn of the project session, inspect the project repository, add to the field notes and decide what the owner decides. At the handover, run the sample again, read the audit's shape matches again, walk the regions in the app, and ask the human to look before accepting. Human: nothing until then.
Workspace: /docs/upstream/workstreams/active/chore-field-test-0-9/
Repository / branch: `edwardansberg/progress-driven-sdlc` (origin); `claude/chore-field-test-0-9`
Implementation base: `92785aca791e1bfe2834e536d2648aaa5ce5e15d` (origin/main, version 0.9.0)
Snapshot observation: 2026-12-01, agent session (Claude). Working tree clean. Local `main` is stale and untouched, as is a second worktree outside this checkout.

## Goal and scope

Find out how the framework holds up over the whole life of a real project, and collect what to change. The project is `open-human-body`: an open-source 3D model of the human body in the browser, generated from the template at version 0.9.0, with its local copy in a folder of that name next to this checkout. Project sessions build it. This session owns the project, tests the framework and controls the flow.

Included:

- Starting and following the project's sessions, and inspecting its repository after each of their turns.
- The owner's part in the project: product decisions, trying each result, acceptance, the word to merge and to release.
- The tester's field notes in this workspace, and a report for the human when the project is final.
- A change to the framework during the project only if a rule makes real work impossible.

Excluded: building the product in this repository; a wholesale revision of the framework before the project is final; merge and version tags here without the human's word.

## Decisions and authorization

Human reference: repository owner, chat instructions of 2026-11-30 and 2026-12-01. Their words: [decisions](/docs/upstream/workstreams/active/chore-field-test-0-9/decisions.md).

- The field test replaces the second sandbox run. This session controls it and is the tester.
- This session is the owner of the project, appointed by the human; the building session builds. The human keeps: spending, irrecoverable deletion, downloads beyond the named ones, anything outside that repository, a change of purpose or licence, and the word for version 1.0.
- Product: share-alike data is approved; where no open data exists, parts are modelled by hand.
- The framework changes during the test only for a blocking rule; one revision pass at the end.
- Direct execution, and few messages to the human.
- No standing agreement is recorded for this repository. This branch and its draft pull request are published; merge and version tags need the human's word.

## Acceptance criteria and plan

Human-facing scope: when the project reaches its final release, the human gets a report: what worked, what blocked, and what to change in the framework, each with its evidence.

- [x] Start: the project's first session, with the kickoff relayed by this session.
- [ ] Follow each project goal from plan to release, with a field-notes entry for each turn that shows something.
  - Goal 1, explorable body: accepted, released as 0.1.0 on 2026-12-01, receipt `live-2026-12-01`.
  - Goal 2, complete body: accepted too early, released as 0.2.0, receipt `live-2026-12-01.2`. The human saw a face without muscles and almost without nerves.
  - Goal 3, second pass: the builder's audit and 1,124 more parts are on its branch, not handed over. This session sent an early review. It accepts with its own [sample](/docs/upstream/workstreams/active/chore-field-test-0-9/acceptance-sample.md), a walk through the app and the human's look.
  - Movement: postponed by the human on 2026-12-01.
- [ ] Blockers: change in the framework only what stops the work; record everything else.
- [ ] The report, and a proposal for the next revision.

Agent execution: the tester's notes are the [field notes](/docs/upstream/workstreams/active/chore-field-test-0-9/field-notes.md). The project agent keeps its own in the project, `docs/field-notes.md`. After a lost context, this record and those notes are the memory: read both, then look at the project repository and at the linked sessions. The builder session continues through compaction, as the human prefers; a fresh session that resumes from the records stays untried.

## Evidence and unresolved risks

Observed up to 2026-12-01; details are in the field notes.

- Setup followed the start page, and both releases the default order: closeout, merge, release, receipt, then a documents-only change. This session tried each result from a fresh clone and opened the public site.
- Reading weight: a first session that is handed a whole goal read 52,710 bytes of framework text at its start. The routine base in the project was 13,984 bytes after the first goal and 15,830 after the second, with no workstream open.
- The authority page's two sentences on relayed agreements conflict, and the framework has no word for a delegate of the human. Both cost the human messages.
- This session accepted "Complete body" on criteria that came from the builder's own list of gaps. No outside reference defined complete, and the human found the gap with one look.
- In the second pass the builder's audit read two outside references by its own rules and counted about a dozen missing structures as present. This session's sample and a read of all 209 shape matches found them.
- One tool and one model again. This session knows the framework's history; the project sessions do not.

## Human review and next gate

No review is due here until the project is final or a reserved decision comes up. Each release of the project is reported to the human in a short briefing.
