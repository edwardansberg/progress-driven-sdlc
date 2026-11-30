# Active workstream: refactor-lean-context-release-receipts

State revision: build-4
Status: Implementing
Current gate: None. The owner asked for direct execution of round 4.
Next action: Agent finishes round 4, runs the checks, publishes and hands the candidate over for review.
Workspace: /docs/upstream/workstreams/active/refactor-lean-context-release-receipts/
Repository / branch: `edwardansberg/progress-driven-sdlc` (origin); `claude/refactor-lean-context-release-receipts`
Implementation base: `1c758e00475b8358e3ccec0d37b645bfc23b2a8c` (origin/main, merge of pull request 10)
Snapshot observation: 2026-11-30, agent session (Claude). Round 4 started from a clean tree at `85d6f89`. Local `main` is stale and untouched; a second worktree outside this checkout is untouched.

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
- Agent choices inside round 4, for the owner's review: the folder name `docs/framework/` with a flat layout; a licence copy inside the folder; no starter files for runbooks and security; upstream archives kept under `docs/upstream/`; a signpost at the old adoption path; the Blueprint removal and the pipeline as separate commits.

## Acceptance criteria and plan

Human-facing scope: a routine session loads a third or less of the earlier base text; each working step has one page; a closeout written before merge stays true after release; a visitor understands the README without programming vocabulary; a framework update replaces one folder.

- [x] Rounds 1 to 3: see the goal above and [verification](/docs/upstream/workstreams/active/refactor-lean-context-release-receipts/verification.md).
- [ ] Round 4, layout: move files, rewrite links, start page, adoption guide, upstream record location.
- [ ] Round 4, rules: limits, proportional checkpoints, plain words, review path, rollback target, lost context, removals.
- [ ] Round 4, checks: script, pipeline, scenarios, changelog map, size budget.

Agent execution: the old-to-new path map is the "Moved" section of the [changelog](/docs/upstream/CHANGELOG.md). Commit the restructure, then the Blueprint removal, then the pipeline; push; record the candidate; send the briefing.

## Evidence and unresolved risks

Results up to candidate `773b3e9` are in [verification](/docs/upstream/workstreams/active/refactor-lean-context-release-receipts/verification.md). Round 4 has no results yet.

- No live session, fresh context or second tool has exercised any of these rules. The owner plans a sandbox project as the next work.
- Paths moved twice within one unreleased change; only the changelog map guards adopters' links.

## Human review and next gate

After round 4: the owner reviews the candidate through its draft pull request. Acceptance, merge and the first version tag are separate later decisions.
