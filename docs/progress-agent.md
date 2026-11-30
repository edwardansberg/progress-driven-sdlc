# Active workstream: refactor-lean-context-release-receipts

State revision: candidate-3
Status: Ready for user validation
Current gate: Owner review of candidate `773b3e945a02d31ee42c82246d606918955a9a5a`
Next action: Owner reviews the candidate through its draft pull request, then accepts it or describes corrections. Agent then applies corrections.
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
- Upstream-only material in its own directory with a size budget, reusable scenarios and a release-tag procedure; a changelog with migration notes.
- Optional features (Project Blueprint, visual explanations) in one optional directory. The execution and review loop is removed after a validity review.
- Sub-agents as a routine capability: the earlier permission gate on delegation is removed.
- Default agreement aligned with the practiced flow: draft pull request updates and named test environments are routine; merge and live deployment stay human-only.
- Provider-neutral commit attribution; root-relative links in workstream records so archiving needs no link rewriting.
- The MIT licence that the owner chose, with its notice kept in generated and adopting projects.

Excluded: marking the pull request ready, merge, neutral release packaging, tags, repository settings, rewriting the blueprint contract beyond link fixes, and any application or tooling code.

## Decisions and authorization

Human reference: repository owner, chat instructions of 2026-11-30. First: review the framework for gaps, naming base context weight, navigation complexity, an overloaded README and the stale-documentation race at merge and deployment. Second, after the review findings: "please proceed with all suggestions. create a new branch for yourself and work there."

- Direct execution: Yes, for the review's suggestions. No separate plan-approval wait.
- Covered actions: a new branch, implementation, checks, in-scope fixes, document updates and local commits on that branch.
- Publication: the owner authorized a push of this branch and a draft pull request on 2026-11-30 ("mit (with attribution), push + draft pr").
- Not covered: marking the pull request ready, merge, packaging, tags or releases, repository settings. Ask before each.
- Standing agreement: none is recorded for this session in [context](/docs/context.md#standing-working-agreement); the scope above is the whole grant.
- Decision: the licence is MIT, chosen by the owner on 2026-11-30. The agent had recommended MIT No Attribution because the notice follows the template into every generated repository; the owner chose attribution. The notice therefore travels as `docs/FRAMEWORK-LICENSE`.
- Decision: remove the execution and review loop. The owner asked on 2026-11-30 for a validity review and judged removal safe. The review found no controller or validator in the repository or its history, no recorded run, a transport that the contract's own source notes limit to manual relay, and a protocol fixed to two named tools.
- Decision: remove the sub-agent toggle. Owner, 2026-11-30. The repository and its history contain no literal toggle or record field. The only restriction was the delegation rule, "only when useful and permitted", with the single-agent wording around it; both were rewritten so that sub-agents are routine. Open point: a toggle outside this repository, for example in a downstream project or a tool setting, is not addressed.
- Decision: the copyright line in `LICENSE` keeps the repository owner's public GitHub name and the year 2026. The agent wrote it as a default; the owner confirmed it on 2026-11-30 ("Yes, keep it").

Changes of default behavior that need the owner's explicit review, each described in the [changelog](/docs/upstream/CHANGELOG.md#review-before-updating):

- The default agreement now covers a draft pull request, and test deployment to an environment that the agreement names.
- The kickoff prompt asks for the plan before building; the earlier prompt authorized direct execution.
- Provenance moved from the product README to context; new projects replace the README entirely.
- Optional and upstream-only files moved; legacy anchors were dropped.
- Sub-agents need no permission, and the review loop no longer exists.

## Acceptance criteria and plan

Human-facing scope: a routine session loads roughly a third or less of the earlier base text; each of the owner's five working steps has one page that says what to do; a closeout written before merge stays true after live deployment; a visitor understands the README without programming vocabulary.

- [x] Package 1, status rule and release receipts: reference "Records and status", close playbook, checkpoint status line, statuses, roadmap and scaffold wording.
- [x] Package 2, lean routing: `AGENTS.md`, reference core, five playbooks, short workstream conventions.
- [x] Package 3, human surface: README, human guide, context starter with provenance, changelog.
- [x] Package 4, structure: optional directory, upstream directory with budget, scenarios and release tagging; adoption guide and indexes updated.
- [x] Package 5, verification and review material: link check, stale-reference scan, size report, rule map, scenario walk, proposed neutral starters, review briefing.

Agent execution: complete for the candidate. After review: apply corrections on this branch and publish them under the owner's authorization for this branch. Packaging the neutral release tree follows [template maintenance](/docs/upstream/maintain-template.md) and needs its own authorization: move the two files from `starters/` into place and remove this workspace in a forward commit.

## Evidence and unresolved risks

Results for candidate `7da0710`, observed 2026-11-30 in the local checkout. Details and limits: [verification](/docs/workstreams/active/refactor-lean-context-release-receipts/verification.md).

- Check: local links and fragments. Scope: 31 Markdown files, 139 links. Result: Passed.
- Check: stale references to moved paths and anchors. Result: Passed.
- Check: whitespace. Result: Passed.
- Check: size budget. Result: Passed.
- Check: rule map from the base to the candidate. Result: Passed after eleven rules were restored; see [rule map](/docs/workstreams/active/refactor-lean-context-release-receipts/rule-map.md).
- Check: static walk of 16 release scenarios. Result: Passed after three gaps in `AGENTS.md` were fixed.
- Check: neutral release tree. Result: Skipped; packaging is not authorized.
- Check: token counts. Result: Skipped; no tokenizer installed. Bytes are reported.

Results for candidate `7c3eeae`, which adds the licence and its references: links Passed for 33 Markdown files and 154 links; whitespace Passed; root README 4,190 of 5,000 bytes. The other checks were not repeated and keep their scope `7da0710`; the licence change touches nothing that they cover.

Results for candidate `773b3e9`, which removes the loop and makes sub-agents routine: links Passed for 32 Markdown files and 142 links; leftover scan for loop, controller and delegation wording Passed; whitespace Passed; size budget Passed, with `AGENTS.md` at 6,247 of 6,500 bytes and the reference at 15,904 of 16,000. Scenario 14 was revised and scenario 17 added; a static walk of both Passed. The other checks keep their earlier scope.

Verified current behavior at `773b3e9`: required reading at session start fell from 42,644 to 9,473 bytes; at workstream start from 57,148 to 15,554; at closeout from 53,453 to 21,462. All Markdown in the proposed release tree fell from 158,964 to 127,768 bytes, mostly through the removed loop contract.

Unresolved risks:

- Inference requiring validation: a shorter always-loaded contract improves agent compliance. Every check above is a document check by the agent that wrote the candidate. No live session, fresh context or second tool has exercised the new rules.
- An agent that reads only `AGENTS.md` now misses reference detail unless a trigger sends it there. The scenarios are the guard; a live run of them is the missing evidence.
- Adopters' own records link to anchors that moved. The changelog map and the adoption guide's stale-reference scan cover this only when an update is run.
- Root-relative links resolve on GitHub and in common editors; other Markdown viewers may not resolve them.
- The size limits were set in this workstream. The reference is 96 bytes under its limit, so its next addition must remove or move text first.
- Sub-agent use is now unrestricted by the framework. How well agents integrate sub-agent results under the new rules is untested, like the rest.

## Human review and next gate

Candidate: `773b3e945a02d31ee42c82246d606918955a9a5a` on `claude/refactor-lean-context-release-receipts`. The owner reviews the candidate, with attention to the five default changes above. One point is open: whether the sub-agent change covers the toggle that the owner meant. Corrections return this work to Implementing. Acceptance, packaging, merge and the first version tag are separate later decisions.
