# Active workstream: refactor-lean-context-release-receipts

State revision: candidate-4.5
Status: Ready for user validation
Current gate: Owner decides which findings of the live test to apply, then validates candidate `cf0b2fe50fd47543da39f8eb3b439c5c6c45b1d6` or its successor
Next action: Owner chooses among the findings. Agent applies the chosen ones as round 5 and repeats the checks. Then the owner accepts the candidate or asks for changes.
Workspace: /docs/upstream/workstreams/active/refactor-lean-context-release-receipts/
Repository / branch: `edwardansberg/progress-driven-sdlc` (origin); `claude/refactor-lean-context-release-receipts`
Implementation base: `1c758e00475b8358e3ccec0d37b645bfc23b2a8c` (origin/main, merge of pull request 10)
Snapshot observation: 2026-11-30, agent session (Claude). Working tree clean. Local `main` is stale and untouched, as is a second worktree outside this checkout.

## Goal and scope

Make the framework lighter to load, easier to navigate and free of the stale-status race at merge and deployment, without losing what works: the standing agreement, long autonomous work stretches, detail-first records and the short decision briefing.

- Rounds 1 to 3, candidates `7da0710`, `7c3eeae` and `773b3e9`: the records-and-status rule with release receipts; `AGENTS.md` as the routine contract with a reference and playbooks; the README and human guide; the MIT licence; no review loop; routine sub-agents.
- Round 4, everything from the agent's review of 2026-11-30: one folder for the framework's own text; a start page; the upstream record under `docs/upstream/`; size limits; proportional checkpoints; plain words; a review path and a rollback target; a rule for lost context; a check script with a pipeline; and the removals that the changelog lists.
- Live test: one run in a sandbox project that looks like a new template copy.

Excluded: marking the pull request ready, merge, tags, repository settings and application code in this repository.

## Decisions and authorization

Human reference: repository owner, chat instructions of 2026-11-30. Wording and reasons: [decisions](/docs/upstream/workstreams/active/refactor-lean-context-release-receipts/decisions.md).

- Direct execution in every round; no plan-approval wait.
- Publication: pushes to this branch and its draft pull request are authorized.
- Not covered, ask before each: marking the pull request ready, merge, tags or releases, repository settings.
- Standing agreement: none is recorded for the upstream project; the grants above are the whole permission.
- Owner decisions: MIT with the confirmed copyright line; loop removed; the delegation gate was the sub-agent toggle meant; round 4 in full; a private sandbox repository; the agent runs the live test, "Run it for me".
- Agent choices inside round 4 are open to the owner's review and listed in the decisions file. The Blueprint removal (`da4fced`) and the pipeline (`cf0b2fe`) are separate commits that can be reverted alone.

## Acceptance criteria and plan

Human-facing scope: a routine session loads a third or less of the earlier base text; each working step has one page; a closeout written before merge stays true after release; a visitor understands the README without programming vocabulary; a framework update replaces one folder.

- [x] Rounds 1 to 4: implemented and checked as documents.
- [x] Sandbox and live run 1: [plan, results and findings](/docs/upstream/workstreams/active/refactor-lean-context-release-receipts/live-test.md).
- [ ] Round 5: the corrections that the owner chooses from the seven findings.
- [ ] The owner's acceptance.

Agent execution: after the owner's choice, edit the framework folder, repeat the script and the scenario walk, and name the new candidate. At acceptance, follow the close playbook with the paths under `docs/upstream/`.

## Evidence and unresolved risks

Results for candidate `cf0b2fe`, observed 2026-11-30. Details and earlier candidates: [verification](/docs/upstream/workstreams/active/refactor-lean-context-release-receipts/verification.md).

- Check: release checks by script, locally and in the host's pipeline. Result: Passed.
- Check: stale references; whitespace; rule map for round 4; static walk of 23 scenarios. Result: Passed.
- Check: live run 1 in the sandbox. Result: Passed for scenarios 1, 8, 9, 11, 14, 16, 19 and 21; fifteen scenarios not run; seven findings.

Unresolved risks:

- Weight in practice: the first sandbox session read 49,416 bytes in its kickoff turn, against a planned route of 26,841. Links in the playbooks worked as orders to read, and the reference was read whole.
- The live evidence is one tool, one model and one run on a very small goal, with the owner's part shared between the owner and the agent.
- Paths moved twice within one unreleased change. Only the changelog map guards adopters' links.
- The Blueprint was removed without an answer to whether a real project uses it.

## Human review and next gate

Candidate: `cf0b2fe50fd47543da39f8eb3b439c5c6c45b1d6` on `claude/refactor-lean-context-release-receipts`. Reviewed before: `773b3e945a02d31ee42c82246d606918955a9a5a`.

Open decision: apply all seven findings, which the agent recommends, only the weight fix, or none now. To read the change itself, start in the draft pull request with `AGENTS.md`, `docs/framework/start.md` and `docs/framework/checkpoint.md`. Acceptance, merge and the first version tag are separate later decisions.
