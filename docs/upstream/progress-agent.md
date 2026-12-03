# Active workstream: chore-field-test-0-9

State revision: build-24
Status: Implementing
Current gate: The builder's handover of the whole second movement goal, the collarbone repaired; then the human's second look.
Next action: Human: say whether the collarbone was moved by slider or by dragging. Agent: at the handover, check the whole goal, at 380 px width too, and show it to the human.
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

Human reference: repository owner, chat instructions of 2026-11-30 to 2026-12-03. Their words: [decisions](/docs/upstream/workstreams/active/chore-field-test-0-9/decisions.md).

- The field test replaces the second sandbox run. This session controls it and is the tester.
- This session is the owner of the project, appointed by the human; the building session builds. The human keeps: spending, irrecoverable deletion, downloads beyond the named ones, anything outside that repository, a change of purpose or licence, and the word for version 1.0.
- Product: share-alike data is approved; where no open data exists, parts are modelled by hand.
- Direction, the human: the gaps stay listed and published; the standard list's names stay. On 2026-12-02 the human left the order to this session: the rest of movement, then walking and running, then breathing, heart and metabolism, then the agents' handbook.
- Sessions: one long session each, through compaction, is a goal of the framework that the human wants observed. The test "a fresh session takes over from the records" is pending until the human asks for it.
- The framework changes during the test only for a blocking rule; one revision pass at the end.
- Direct execution, and few messages to the human.
- No standing agreement is recorded for this repository. This branch and its draft pull request are published; merge and version tags need the human's word.

## Acceptance criteria and plan

Human-facing scope: when the project reaches its final release, the human gets a report: what worked, what blocked, and what to change in the framework, each with its evidence.

- [x] Start: the project's first session, with the kickoff relayed by this session.
- [ ] Follow each project goal from plan to release, with a field-notes entry for each turn that shows something.
  - Goals 1 and 2: released as 0.1.0 and 0.2.0, receipts `live-2026-12-01` and `live-2026-12-01.2`. Goal 2 was accepted too early.
  - Goal 3, second pass: accepted at `ce4f33a` after this session's checks and the human's look; released as 0.3.0, receipt `live-2026-12-02`.
  - Goal 4, movement: accepted at `6fcf353` after this session's checks and the human's try; released as 0.4.0, receipt `live-2026-12-03`.
  - Goal 5, movement, second part: first half handed over at `8c78c87`; the human's look of 2026-12-03 passed trunk and neck and returned the collarbone. The whole goal gets one acceptance and one release.
- [ ] Blockers: change in the framework only what stops the work; record everything else.
- [ ] The report, and a proposal for the next revision.

Agent execution: the tester's notes are the [field notes](/docs/upstream/workstreams/active/chore-field-test-0-9/field-notes.md); the owner's yardsticks are the [sample of structures](/docs/upstream/workstreams/active/chore-field-test-0-9/acceptance-sample.md) and the [sample of movements](/docs/upstream/workstreams/active/chore-field-test-0-9/acceptance-sample-movement.md). The project agent keeps its own notes in the project, `docs/field-notes.md`. After a lost context, this record and the field notes are the memory: read both, then look at the project repository and at the linked sessions.

## Evidence and unresolved risks

Observed up to 2026-12-03; details are in the field notes.

- First half of goal 5 at `05b06cb`: 188 tests pass; tables agree with the sample but for two rows. The collarbone's lowering and drawing forwards work, and are hard to see or reach in the human's window of 380 px; this session had checked at 1,280 px only.
- The model still lacks 1,407 of 2,975 structures of the standard list, by the builder's audit.
- The framework has no word for a delegate of the human, and its two sentences on relayed agreements conflict. Both cost the human messages.
- Acceptance against the builder's own list failed once; an outside reference read by the builder's rules failed in part. The owner's own sample and the human's look found both.

## Human review and next gate

The human looks at a result in the preview that this session runs, at `http://localhost:5199`, or after a release on the public site.
