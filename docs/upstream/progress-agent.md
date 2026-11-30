# Active workstream: refactor-lean-context-release-receipts

State revision: candidate-4
Status: Ready for user validation
Current gate: Owner review of candidate `cf0b2fe50fd47543da39f8eb3b439c5c6c45b1d6`
Next action: Owner reviews the candidate through its draft pull request, then accepts it or describes corrections. The owner named a sandbox project as the next work.
Workspace: /docs/upstream/workstreams/active/refactor-lean-context-release-receipts/
Repository / branch: `edwardansberg/progress-driven-sdlc` (origin); `claude/refactor-lean-context-release-receipts`
Implementation base: `1c758e00475b8358e3ccec0d37b645bfc23b2a8c` (origin/main, merge of pull request 10)
Snapshot observation: 2026-11-30, agent session (Claude). Working tree clean at the candidate. Local `main` is stale and untouched; a second worktree outside this checkout is untouched.

## Goal and scope

Make the framework lighter to load, easier to navigate and free of the stale-status race at merge and deployment, without losing what works: the standing agreement, long autonomous work stretches, detail-first records and the short decision briefing.

- Rounds 1 to 3, candidates `7da0710`, `7c3eeae` and `773b3e9`: the records-and-status rule with release receipts; `AGENTS.md` as the routine contract with a reference and five playbooks; a landing-page README and a human guide; the MIT licence; removal of the review loop; sub-agents as a routine capability.
- Round 4, everything from the agent's review of 2026-11-30: one folder for the framework's own text; a one-page start for new projects; the upstream project's record under `docs/upstream/`; size limits for the record and context; proportional checkpoints; plain words and the human's language; a review path and a rollback target; a rule for lost context; a maintained check script with a pipeline; removal of duplicate lists, the handoff packet, the open-through-release variation, `docs/old/`, the default-path application experience page and the Project Blueprint.

Excluded: marking the pull request ready, merge, tags, repository settings and application code.

## Decisions and authorization

Human reference: repository owner, chat instructions of 2026-11-30. Wording and reasons: [decisions](/docs/upstream/workstreams/active/refactor-lean-context-release-receipts/decisions.md).

- Direct execution in every round; no plan-approval wait.
- Publication: pushes to this branch and its draft pull request are authorized.
- Not covered, ask before each: marking the pull request ready, merge, tags or releases, repository settings.
- Standing agreement: none is recorded for the upstream project; the grants above are the whole permission.
- Owner decisions: MIT with the confirmed copyright line; loop removed; the delegation gate was the sub-agent toggle meant; round 4 in full, "please apply everything you brought to the table".
- Agent choices inside round 4, for the owner's review: the folder name `docs/framework/` with a flat layout; a licence copy inside the folder; no starter files for runbooks and security; upstream archives kept under `docs/upstream/`; a signpost at the old adoption path; the Blueprint removal (`da4fced`) and the pipeline (`cf0b2fe`) as separate commits that can be reverted alone.

## Acceptance criteria and plan

Human-facing scope: a routine session loads a third or less of the earlier base text; each working step has one page; a closeout written before merge stays true after release; a visitor understands the README without programming vocabulary; a framework update replaces one folder.

- [x] Rounds 1 to 3.
- [x] Round 4, layout: files moved, links rewritten, start page, adoption guide, upstream record location.
- [x] Round 4, rules: limits, proportional checkpoints, plain words, review path, rollback target, lost context, removals.
- [x] Round 4, checks: script, pipeline, scenarios, changelog map, size budget.

Agent execution: complete for the candidate. After review, apply corrections on this branch. At acceptance, follow the close playbook with the paths under `docs/upstream/`.

## Evidence and unresolved risks

Results for candidate `cf0b2fe`, observed 2026-11-30. Details, limits and earlier candidates: [verification](/docs/upstream/workstreams/active/refactor-lean-context-release-receipts/verification.md).

- Check: release checks by script, local run. Result: Passed. 0 errors in 29 Markdown files with 129 local links, the size budget and the neutral state.
- Check: the same script in the host's pipeline for pull request 11. Result: Passed.
- Check: stale references and leftover wording; whitespace; rule map for round 4. Result: Passed.
- Check: static walk of 23 scenarios. Result: Passed.

Verified current behavior at `cf0b2fe`: with starter files, a session start reads 9,771 bytes and a new project's first session 26,841, from 40,121 at candidate 3. Routine reading grew by three to nine percent against candidate 3.

Unresolved risks:

- Inference requiring validation: agents follow these rules better. Apart from the pipeline run, every check is a document check by the agent that wrote the candidate. No live session, fresh context or second tool has exercised the rules.
- Round 4 changed many rules in one pass; a regression would show only in use.
- Paths moved twice within one unreleased change. Only the changelog map guards adopters' links.
- The Blueprint was removed without an answer to whether a real project uses it.
- `AGENTS.md` is 32 bytes under its size limit.

## Human review and next gate

Candidate: `cf0b2fe50fd47543da39f8eb3b439c5c6c45b1d6` on `claude/refactor-lean-context-release-receipts`. Reviewed before: `773b3e945a02d31ee42c82246d606918955a9a5a`.

How to review: in the draft pull request, read `AGENTS.md`, then `docs/framework/start.md` and `docs/framework/checkpoint.md`; then the agent choices above and "Review before updating" in the [changelog](/docs/upstream/CHANGELOG.md#review-before-updating). No decision is open. Acceptance, merge and the first version tag are separate later decisions.
