# Active workstream: chore-field-test-0-9

State revision: build-11
Status: Implementing
Current gate: The human's look at the second pass of the project's body, and two decisions of the human: the names from the standard list, and what comes after this pass.
Next action: Human: look at the result and answer the two decisions in the briefing. Agent: after the human's look, accept or return the result as the project's owner, give the words to merge and to release, and follow the next goal.
Workspace: /docs/upstream/workstreams/active/chore-field-test-0-9/
Repository / branch: `edwardansberg/progress-driven-sdlc` (origin); `claude/chore-field-test-0-9`
Implementation base: `92785aca791e1bfe2834e536d2648aaa5ce5e15d` (origin/main, version 0.9.0)
Snapshot observation: 2026-12-01, agent session (Claude). Working tree clean. Local `main` is stale and untouched, as is a second worktree outside this checkout.

## Goal and scope

Find out how the framework holds up over the whole life of a real project, and collect what to change. The project is `open-human-body`: an open-source 3D model of the human body in the browser, generated from the template at version 0.9.0, with its local copy in a folder of that name next to this checkout. A project session builds it. This session owns the project, tests the framework and controls the flow.

Included:

- Following the project's session, and inspecting its repository after each of its turns.
- The owner's part in the project: product decisions, trying each result, acceptance, the word to merge and to release.
- The tester's field notes in this workspace, and a report for the human when the project is final.
- A change to the framework during the project only if a rule makes real work impossible.

Excluded: building the product in this repository; a wholesale revision of the framework before the project is final; merge and version tags here without the human's word.

## Decisions and authorization

Human reference: repository owner, chat instructions of 2026-11-30 and 2026-12-01. Their words: [decisions](/docs/upstream/workstreams/active/chore-field-test-0-9/decisions.md).

- The field test replaces the second sandbox run. This session controls it and is the tester.
- This session is the owner of the project, appointed by the human; the building session builds. The human keeps: spending, irrecoverable deletion, downloads beyond the named ones, anything outside that repository, a change of purpose or licence, and the word for version 1.0.
- Product: share-alike data is approved; where no open data exists, parts are modelled by hand.
- Sessions: one long session each, through compaction, is a goal of the framework that the human wants observed. The test "a fresh session takes over from the records" is pending until the human asks for it.
- The framework changes during the test only for a blocking rule; one revision pass at the end.
- Direct execution, and few messages to the human.
- No standing agreement is recorded for this repository. This branch and its draft pull request are published; merge and version tags need the human's word.

## Acceptance criteria and plan

Human-facing scope: when the project reaches its final release, the human gets a report: what worked, what blocked, and what to change in the framework, each with its evidence.

- [x] Start: the project's first session, with the kickoff relayed by this session.
- [ ] Follow each project goal from plan to release, with a field-notes entry for each turn that shows something.
  - Goal 1, explorable body: released as 0.1.0, receipt `live-2026-12-01`.
  - Goal 2, complete body: accepted too early, released as 0.2.0, receipt `live-2026-12-01.2`.
  - Goal 3, second pass: handed over at project commit `ce4f33a`. It passed this session's checks; the acceptance waits for the human's look.
  - After it: the human decides between movement and more completeness.
- [ ] Blockers: change in the framework only what stops the work; record everything else.
- [ ] The report, and a proposal for the next revision.

Agent execution: the tester's notes are the [field notes](/docs/upstream/workstreams/active/chore-field-test-0-9/field-notes.md); the owner's yardstick is the [acceptance sample](/docs/upstream/workstreams/active/chore-field-test-0-9/acceptance-sample.md). The project agent keeps its own notes in the project, `docs/field-notes.md`. After a lost context, this record and the field notes are the memory: read both, then look at the project repository and at the linked sessions.

## Evidence and unresolved risks

Observed up to 2026-12-01; details are in the field notes.

- Second pass at `ce4f33a`, checked by this session on a clean copy: 590 of 641 sample structures are in the model or found under another name; the 106 reviewed pairs hold; twelve cranial nerves; eleven regions walked in the app; 110 tests pass on Windows. Not verified: macOS on that commit, where the host cancelled the run; anatomical correctness, by anyone.
- The model still lacks 1,407 of 2,975 structures of the standard list, by the builder's audit.
- Reading weight: a first session read 52,710 bytes of framework text at its start; the routine base in the project is 17,500 bytes.
- The framework has no word for a delegate of the human, and its two sentences on relayed agreements conflict. Both cost the human messages.
- Acceptance against the builder's own list failed once; an outside reference read by the builder's rules failed in part. The owner's own sample and the human's look found both.

## Human review and next gate

The human looks at the second pass in the preview that this session runs from its review copy, at `http://localhost:5199`, or after a release on the public site. Decisions and options are in the [briefing](/docs/upstream/progress.md).
