# Active workstream: refactor-lean-context-release-receipts

State revision: candidate-4.4
Status: Ready for user validation
Current gate: Owner validation of candidate `cf0b2fe50fd47543da39f8eb3b439c5c6c45b1d6`, starting with a live test in the sandbox
Next action: Owner gives acceptance, merge and release in the sandbox session; agent supplies facts, inspects and records. Then owner accepts the candidate or asks for changes.
Workspace: /docs/upstream/workstreams/active/refactor-lean-context-release-receipts/
Repository / branch: `edwardansberg/progress-driven-sdlc` (origin); `claude/refactor-lean-context-release-receipts`
Implementation base: `1c758e00475b8358e3ccec0d37b645bfc23b2a8c` (origin/main, merge of pull request 10)
Snapshot observation: 2026-11-30, agent session (Claude). Working tree clean. Local `main` is stale and untouched, as is a second worktree outside this checkout.

## Goal and scope

Make the framework lighter to load, easier to navigate and free of the stale-status race at merge and deployment, without losing what works: the standing agreement, long autonomous work stretches, detail-first records and the short decision briefing.

- Rounds 1 to 3, candidates `7da0710`, `7c3eeae` and `773b3e9`: the records-and-status rule with release receipts; `AGENTS.md` as the routine contract with a reference and playbooks; the README and human guide; the MIT licence; no review loop; routine sub-agents.
- Round 4, everything from the agent's review of 2026-11-30: one folder for the framework's own text; a one-page start for new projects; the upstream project's record under `docs/upstream/`; size limits for the record and context; proportional checkpoints; plain words; a review path and a rollback target; a rule for lost context; a check script with a pipeline; and the removals that the changelog lists.
- Live test: a fresh session in a sandbox project that looks like a new template copy.

Excluded: marking the pull request ready, merge, tags, repository settings and application code in this repository.

## Decisions and authorization

Human reference: repository owner, chat instructions of 2026-11-30. Wording and reasons: [decisions](/docs/upstream/workstreams/active/refactor-lean-context-release-receipts/decisions.md).

- Direct execution in every round; no plan-approval wait.
- Publication: pushes to this branch and its draft pull request are authorized.
- Not covered, ask before each: marking the pull request ready, merge, tags or releases, repository settings.
- Standing agreement: none is recorded for the upstream project; the grants above are the whole permission.
- Owner decisions: MIT with the confirmed copyright line; loop removed; the delegation gate was the sub-agent toggle meant; round 4 in full; a sandbox with its own private GitHub repository; the agent runs the test and answers there in the owner's place, "Run it for me".
- Agent choices inside round 4 are open to the owner's review and listed in the decisions file. The Blueprint removal (`da4fced`) and the pipeline (`cf0b2fe`) are separate commits that can be reverted alone.

## Acceptance criteria and plan

Human-facing scope: a routine session loads a third or less of the earlier base text; each working step has one page; a closeout written before merge stays true after release; a visitor understands the README without programming vocabulary; a framework update replaces one folder.

- [x] Rounds 1 to 4: implemented and checked as documents.
- [x] Sandbox: private repository and local copy created from the candidate's tree.
- [ ] Live test: the agent drives the [test plan](/docs/upstream/workstreams/active/refactor-lean-context-release-receipts/live-test.md) in a fresh session and records the results there.
- [ ] Corrections from the live test, then the owner's acceptance.

Agent execution: after each reply of the sandbox session, inspect its commits, records, pull request and tags, note the result in the test plan and send the next message. At acceptance, follow the close playbook with the paths under `docs/upstream/`.

## Evidence and unresolved risks

Results for candidate `cf0b2fe`, observed 2026-11-30. Details, limits, reading costs and earlier candidates: [verification](/docs/upstream/workstreams/active/refactor-lean-context-release-receipts/verification.md).

- Check: release checks by script, local run. Result: Passed. 0 errors in 29 Markdown files with 129 local links, the size budget and the neutral state.
- Check: the same script in the host's pipeline for pull request 11. Result: Passed.
- Check: stale references and leftover wording; whitespace; rule map for round 4. Result: Passed.
- Check: static walk of 23 scenarios. Result: Passed.
- Check: sandbox equals the candidate. Result: Passed. The sandbox's one commit, `b89dd6f`, has tree `73c356b`, the tree of upstream `217164a`. Its copy of the pipeline was skipped there, as designed.
- Check: live run of the scenarios. Result: Pending.

Unresolved risks:

- Inference requiring validation: agents follow these rules better. Apart from the pipeline runs, every check is a document check by the agent that wrote the candidate.
- Round 4 changed many rules in one pass; a regression would show only in use.
- Paths moved twice within one unreleased change. Only the changelog map guards adopters' links.
- The Blueprint was removed without an answer to whether a real project uses it.

## Human review and next gate

Candidate: `cf0b2fe50fd47543da39f8eb3b439c5c6c45b1d6` on `claude/refactor-lean-context-release-receipts`. Reviewed before: `773b3e945a02d31ee42c82246d606918955a9a5a`.

How to validate: read the live-test results once they are recorded. To read the change itself, start in the draft pull request with `AGENTS.md`, `docs/framework/start.md` and `docs/framework/checkpoint.md`, then "Review before updating" in the [changelog](/docs/upstream/CHANGELOG.md#review-before-updating). Acceptance, merge and the first version tag are separate later decisions.
