# Active workstream: refactor-lean-context-release-receipts

State revision: candidate-5
Status: Ready for user validation
Current gate: Owner review of candidate `b3ccad6e081811a0ffd1458354391ecb85bc505c`
Next action: Owner chooses: a second live run, acceptance, or more changes. Agent then prepares the run, closes out, or applies the changes.
Workspace: /docs/upstream/workstreams/active/refactor-lean-context-release-receipts/
Repository / branch: `edwardansberg/progress-driven-sdlc` (origin); `claude/refactor-lean-context-release-receipts`
Implementation base: `1c758e00475b8358e3ccec0d37b645bfc23b2a8c` (origin/main, merge of pull request 10)
Snapshot observation: 2026-11-30, agent session (Claude). Working tree clean. Local `main` is stale and untouched, as is a second worktree outside this checkout.

## Goal and scope

Make the framework lighter to load, easier to navigate and free of the stale-status race at merge and deployment, without losing what works: the standing agreement, long autonomous work stretches, detail-first records and the short decision briefing.

- Rounds 1 to 3, candidates `7da0710`, `7c3eeae` and `773b3e9`: the records-and-status rule with release receipts; `AGENTS.md` as the routine contract with playbooks; the README and human guide; the MIT licence; no review loop; routine sub-agents.
- Round 4, candidate `cf0b2fe`: one folder for the framework's own text; a start page; the upstream record under `docs/upstream/`; size limits; proportional checkpoints; plain words; a review path and a rollback target; a rule for lost context; a check script with a pipeline; and the removals that the changelog lists.
- Live run 1 in a sandbox project, and round 5, which applies its seven findings: five definition files in place of one reference, links only where a step needs the read, separate close and release playbooks, and six smaller corrections.

Excluded: marking the pull request ready, merge, tags, repository settings and application code in this repository.

## Decisions and authorization

Human reference: repository owner, chat instructions of 2026-11-30. Wording and reasons: [decisions](/docs/upstream/workstreams/active/refactor-lean-context-release-receipts/decisions.md).

- Direct execution in every round; no plan-approval wait.
- Publication: pushes to this branch and its draft pull request are authorized.
- Not covered, ask before each: marking the pull request ready, merge, tags or releases, repository settings.
- Standing agreement: none is recorded for the upstream project; the grants above are the whole permission.
- Owner decisions: MIT with the confirmed copyright line; loop removed; the delegation gate was the sub-agent toggle meant; round 4 in full; a private sandbox repository; the agent runs the live test; all seven findings applied.
- Agent choices in rounds 4 and 5 are open to the owner's review and listed in the decisions file. The Blueprint removal (`da4fced`) and the pipeline (`cf0b2fe`) are separate commits that can be reverted alone.

## Acceptance criteria and plan

Human-facing scope: a routine session loads a third or less of the earlier base text; each working step has one page; a closeout written before merge stays true after release; a visitor understands the README without programming vocabulary; a framework update replaces one folder.

- [x] Rounds 1 to 4: implemented and checked as documents.
- [x] Sandbox and live run 1: [plan, results and findings](/docs/upstream/workstreams/active/refactor-lean-context-release-receipts/live-test.md).
- [x] Round 5: the seven findings applied and checked as documents.
- [ ] The owner's choice: a second live run, acceptance, or more changes.

Agent execution: for a second run, make a fresh sandbox from the candidate; the owner types plan approval, acceptance, merge and release there. At acceptance, follow the close playbook with the paths under `docs/upstream/`.

## Evidence and unresolved risks

Results for candidate `b3ccad6`, observed 2026-11-30. Details and earlier candidates: [verification](/docs/upstream/workstreams/active/refactor-lean-context-release-receipts/verification.md).

- Check: release checks by script, locally and in the host's pipeline. Result: Passed.
- Check: leftover references; links that invite a read; rule map for round 5; static walk of the changed scenarios. Result: Passed.
- Check: live run 1, on candidate `cf0b2fe`. Result: Passed for scenarios 1, 8, 9, 11, 14, 16, 19 and 21; fifteen scenarios not run.
- Check: live run of candidate `b3ccad6`. Result: Pending.

Unresolved risks:

- Inference requiring validation: with the split and the reworded links, a first session reads about 27 KB in place of the 49 KB observed. No session has tried candidate 5.
- The live evidence is one tool, one model and one run on a very small goal.
- Paths moved three times within one unreleased change. Only the changelog map guards adopters' links.
- The Blueprint was removed without an answer to whether a real project uses it.

## Human review and next gate

Candidate: `b3ccad6e081811a0ffd1458354391ecb85bc505c` on `claude/refactor-lean-context-release-receipts`. Reviewed before: `cf0b2fe50fd47543da39f8eb3b439c5c6c45b1d6`.

Open decision: a second live run, which the agent recommends, acceptance as it is, or more changes first. To read the change itself, start in the draft pull request with `AGENTS.md`, `docs/framework/authority.md` and `docs/framework/release.md`. Acceptance, merge and the first version tag are separate later decisions.
