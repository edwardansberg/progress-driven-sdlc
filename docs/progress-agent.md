# Active workstream: refactor-lean-context-release-receipts

State revision: plan-1
Status: Implementing
Current gate: Direct execution authorized; next human gate is review of the candidate
Next action: Agent implements the packages below, verifies them and returns a review briefing.
Workspace: /docs/workstreams/active/refactor-lean-context-release-receipts/
Repository / branch: `edwardansberg/progress-driven-sdlc` (origin); `claude/refactor-lean-context-release-receipts`
Implementation base: `1c758e00475b8358e3ccec0d37b645bfc23b2a8c` (origin/main, merge of pull request 10)
Snapshot observation: 2026-11-30, agent session (Claude). Working tree clean at `fa427ac`, whose tree equals the base. Local `main` is stale at `2c77ab0` and was not touched. A second worktree exists outside this checkout and was not touched.

## Goal and scope

Make the framework lighter to load, easier to navigate and free of the stale-status race at merge and deployment, without losing the behaviors that work today: the standing agreement, long autonomous work stretches, detail-first records and the short decision briefing.

Included:

- A rule that documents record decisions and revision-bound observations, never live publication, merge or deployment status, plus release receipts as the home of release state.
- `AGENTS.md` as the complete routine-session contract; the core as a reference read by section; five one-page playbooks by phase.
- A landing-page README, a plain-language human guide with glossary and prompts, and framework provenance moved to context.
- Maintainer-only material in its own directory with a size budget, reusable scenarios and a release-tag procedure; a changelog with migration notes.
- Optional features (review loop, Project Blueprint, visual explanations) in one optional directory, with their fields removed from starters.
- Default agreement aligned with the practiced flow: draft pull request updates and named test environments are routine; merge and live deployment stay human-only.
- Provider-neutral commit attribution; root-relative links in workstream records so archiving needs no link rewriting.

Excluded: choosing a licence (owner decision), pushing, pull request actions, merge, neutral release packaging, tags, repository settings, rewriting the optional loop and blueprint contracts beyond link and gate fixes, and any application or tooling code.

## Decisions and authorization

Human reference: repository owner, chat instructions of 2026-11-30. First: review the framework for gaps, naming base context weight, navigation complexity, an overloaded README and the stale-documentation race at merge and deployment. Second, after the review findings: "please proceed with all suggestions. create a new branch for yourself and work there."

- Direct execution: Yes, for the review's suggestions. No separate plan-approval wait.
- Covered actions: a new branch, implementation, checks, in-scope fixes, document updates and local commits on that branch.
- Not covered: push, pull request, merge, packaging, tags or releases, repository settings. Ask before each.
- Standing agreement: none is recorded for this session in [context](/docs/context.md#standing-working-agreement); the scope above is the whole grant.
- Open decision: licence. The agent recommends a no-attribution licence because template text is copied into every generated repository; the owner chooses.
- Behavior changes that need the owner's explicit review: the wider default agreement (draft pull request, named test environment), provenance leaving the product README, moved optional and maintainer paths, and dropped legacy anchors.

## Acceptance criteria and plan

Human-facing scope: after this work a routine session loads roughly a third of today's base text; each of the owner's five working steps has one page that says what to do; the closeout written before merge stays true after live deployment; a visitor understands the README without programming vocabulary.

- [ ] Package 1, status rule and release receipts: reference rule, close playbook, checkpoint status line, statuses, roadmap and scaffold wording. Evidence: no maintained text asks a tracked file to state pushed, merged or deployed status.
- [ ] Package 2, lean routing: `AGENTS.md`, reference core, five playbooks, short workstream conventions. Evidence: byte counts before and after for the routine base; every rule in the old core mapped to a new home or a recorded removal.
- [ ] Package 3, human surface: README, human guide, context starter with provenance, changelog. Evidence: README free of legacy anchors and placeholder provenance; prompts match the default agreement.
- [ ] Package 4, structure: optional directory, maintainers directory with budget, scenarios and release tagging; adoption guide and indexes updated. Evidence: all local links and fragments resolve; no stale path remains in maintained text.
- [ ] Package 5, verification and review material: link check, stale-reference scan, size report, scenario walkthrough, proposed neutral starters, review briefing.

Agent execution: write the reference rule first, because every other package cites it. Keep section names that survive (`Standing working agreement`, `Live document contracts`) to limit migration churn. Keep the starter record and briefing as files in the workspace, because this branch's `progress-agent.md` and `progress.md` hold this record until packaging. Commit locally at coherent points. Consult the owner only for the licence and for anything outside the grant.

## Evidence and unresolved risks

- Verified current behavior: base text at `1c758e0` is `AGENTS.md` 3,627 bytes, core 35,310, starter record 1,463, starter context 2,244; all Markdown 158,964 bytes. Measured with `wc -c`; tokens are not measured because no tokenizer is installed.
- Verified current behavior: the stale-status requirement sits in the old core's closeout paragraph and roadmap contract, while the workstream conventions already say no commit is needed to announce a release.
- Inference requiring validation: a shorter always-loaded contract improves agent compliance. Document checks cannot prove this; only use in real sessions can.
- Risk: a rewrite can drop a rule that mattered. Mitigation: the rule map in the workspace and the scenario walkthrough.
- Risk: moved paths break links in adopters' own records. Mitigation: the changelog's migration map; the adoption guide's stale-reference scan.

## Human review and next gate

Next gate: owner reviews the candidate on this branch, decides the licence and says whether to push and open a pull request. Packaging the neutral release tree, merge and tagging stay separate decisions.
