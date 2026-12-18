# Active workstream: chore-field-test-0-9

State revision: build-89
Status: Implementing
Current gate: 0.13.0's receipt; then the site and W8.
Next action: Human: none asked. Agent: check the site; count W8.
Workspace: /docs/upstream/workstreams/active/chore-field-test-0-9/
Repository / branch: `edwardansberg/progress-driven-sdlc` (origin); `claude/chore-field-test-0-9`
Implementation base: `92785aca791e1bfe2834e536d2648aaa5ce5e15d` (origin/main, version 0.9.0)
Snapshot observation: 2026-12-01, agent session (Claude). Local `main` and a second worktree are stale and untouched.

## Goal and scope

Find out how the framework holds up over the whole life of a real project, and collect what to change. The project is `open-human-body`: an open-source 3D model of the human body in the browser, generated from the template at version 0.9.0, with its local copy in a folder of that name next to this checkout. A project session builds it. This session owns the project, tests the framework and controls the flow.

Included:

- Following the project's session, and inspecting its repository after each of its turns.
- The owner's part in the project: product decisions, trying each result, acceptance, the word to merge and to release.
- The tester's field notes in this workspace, and a report for the human when the project is final.

Excluded: building the product in this repository; a wholesale revision of the framework before the project is final.

## Decisions and authorization

Human reference: repository owner, chat instructions of 2026-11-30 to 2026-12-08. Their words: [decisions](/docs/upstream/workstreams/active/chore-field-test-0-9/decisions.md).

- The field test replaces the second sandbox run. This session controls it and is the tester.
- This session is the owner of the project, appointed by the human; the building session builds. The human keeps: spending, irrecoverable deletion, downloads beyond the named ones, anything outside that repository, a change of purpose or licence, and the word for version 1.0.
- Product: share-alike data is approved; where no open data exists, parts are modelled by hand.
- Direction, the human: the gaps stay listed and published; the standard list's names stay. On 2026-12-02 the human left the order to this session: the rest of movement, then walking and running, then breathing, heart and metabolism, then the agents' handbook.
- Sessions: one long session each, through compaction, is a goal of the framework that the human wants observed. The test "a fresh session takes over from the records" is pending until the human asks for it. The human must not have to watch the builder (2026-12-04): no message into its running turn; a timed check as a net.
- The framework changes during the test only for a blocking rule; one revision pass at the end.
- Few messages to the human, who stays out of the builder's session. On 2026-12-08 they sent it this session's prompt (`builder-prompt-2026-12-08.md`) as their own word, for the refused steps and the rest of the roadmap.
- No standing agreement is recorded for this repository. This branch and its draft pull request are published; merge and version tags need the human's word.

## Acceptance criteria and plan

Human-facing scope: when the project reaches its final release, the human gets a report: what worked, what blocked, and what to change in the framework, each with its evidence.

- [x] Start: the project's first session, with the kickoff relayed by this session.
- [ ] Follow each project goal from plan to release, with a field-notes entry for each turn that shows something.
  - Goals 1 to 7 and 9: released as 0.1.0 to 0.8.0; receipts: the `live-*` tags. Goal 2 was accepted too early. In force from goal 5: "Show" turns to the movement; no view moves by itself (the human, 2026-12-04).
  - Goal 6, walking: accepted at `e46ef4d`; a drawn floor showed a fault in the hip's angle. Released four days late: the builder's permission check refused the merge until the human's own word reached its session.
  - Goal 9, running: accepted at `13d81ad`; the data's numbers and Wilson's rib angles allowed, the human, 2026-12-16: "yes, on both".
  - Goal 7, the body's processes: accepted at `1a9caca` with named exceptions; play unseen. Goal 8: accepted at `879037a`, released as 0.9.0. Goal 10: accepted at `64ac685`, exceptions named; released as 0.10.0. Goal 11: accepted at `b7cdccc`, released as 0.11.0; W8 14 to 15 on screen. Goal 12: released as 0.12.0. Goal 13: accepted at `c00a38e`.
- [ ] Blockers: change in the framework only what stops the work; record everything else.
- [ ] The report, and a proposal for the next revision.

Agent execution: the tester's notes are the [field notes](/docs/upstream/workstreams/active/chore-field-test-0-9/field-notes.md); the owner's yardsticks are the [sample of structures](/docs/upstream/workstreams/active/chore-field-test-0-9/acceptance-sample.md) and the [sample of movements](/docs/upstream/workstreams/active/chore-field-test-0-9/acceptance-sample-movement.md). After a lost context, this record and the field notes are the memory: read both, then look at the project repository and at the linked sessions.

## Evidence and unresolved risks

Observed up to 2026-12-16; details: the field notes.

- Version 0.6.0 on the public site, 2026-12-08, at 380 px: walking plays by real clicks and the view stays. Drawn poses a second: 24 at `f447496`. Not tried: the skin, a phone.
- The model still lacks about 1,400 of 2,975 structures of the standard list, by the builder's audit.
- The framework has no word for a delegate of the human, and its two sentences on relayed agreements conflict.
- Acceptance against the builder's own list failed once, and an outside reference in part; the owner's sample, the human's looks and a drawn floor found what those hid.

## Human review and next gate

The human looks at a result in the preview that this session runs, at `http://localhost:5199`, or after a release on the public site.
