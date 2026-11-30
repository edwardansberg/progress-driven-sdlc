# Maintain the Released Template

Scope: development of the upstream Progress-Driven SDLC repository only. Applications delete `docs/upstream/` at initialization and never import it. A solo adopter inherits no pull request requirement from this page. Verify the repository identity before you apply this procedure.

## Product and development boundary

The default branch is the product: reusable guidance and neutral starter memory. Topic branches carry framework work; do not develop on the default branch. Use reviewed pull requests. Commit and push follow the actual [standing agreement](../README.md#standing-working-agreement) and the [publish playbook](../playbooks/publish.md). Marking a pull request ready, review requests and merge need their own authority; implementation or a passing check grants none.

While you work, the branch's `docs/progress-agent.md` and `docs/progress.md` hold the real maintainer record and briefing, with supporting evidence in `docs/workstreams/active/<key>/`. Keep the proposed starter versions of those two files in the workspace. Do not add a second maintainer status system. When you resume a neutralized release candidate, read its pull request and the evidence checkpoint it pins: neutral starter state is not evidence that maintenance was accepted or finished.

## Preserve evidence, then package

1. Start from the inspected released default branch on an authorized topic branch. Read the complete candidate and any pending predecessor records. Record scope and human authority before implementation.
2. Develop and verify within that scope. Commit and push coherent increments under the agreement. Do not turn a maintainer plan into product policy without a deliberate design decision.
3. At the review point, publish the real record and its supporting evidence and keep them intact on the branch. Without publication authority, keep them local and report that limit. A development review candidate need not be a packaged release candidate.
4. When packaging is authorized, first make sure the record and evidence are committed and reachable on the remote. Record the full checkpoint commit and the relevant paths in the pull request description or the packaging commit message. Prefer a normal merge commit so that the checkpoint stays reachable after the branch is deleted; with another merge strategy, first preserve a durable reference that the maintainer approves.
5. In a following forward commit, restore neutral starter memory and remove the maintainer's active and archived bundles from the proposed release tree. This is packaging. It is not acceptance, not a terminal workstream outcome and not permission to destroy evidence. Never discard the only copy of live evidence for a clean-looking tree. The neutral starter briefing is not the maintainer's handoff briefing; that one stays in the evidence checkpoint.
6. Inspect the complete pull request diff and the resulting tree against the inventory below, including files that the last edit did not touch. Run the release checks.
7. The human reviews the exact final candidate. Merge only with explicit permission, required checks satisfied, no unresolved conflict and a resulting tree that is still neutral. Recheck after a base update. Verify the actual default-branch tree after the merge.
8. Tag the release as described under Versions.

If corrections are requested after neutralization, restore the checkpoint into the branch's records under the current request, continue there, and repeat steps 3 to 6. A historical approval is not new permission. Acceptance and packaging results live in the pull request and its commits, never in released starter memory.

## Release checks

- Links: every local link and fragment resolves, including root-relative links.
- Stale references: no maintained file names a path or anchor that the changelog lists as moved.
- Neutral state: the inventory below holds for the whole tree.
- Budget: sizes are inside the limits below.
- Scenarios: walk the [scenarios](scenarios.md) against the candidate.

State what each check proves. These are document checks, not measured usability and not proof of agent behavior.

## Size budget

Measure with `wc -c`. Limits in bytes:

- `AGENTS.md`: 6,500.
- `docs/README.md`: 16,000.
- Each file in `docs/playbooks/`: 5,500.
- Starter `docs/progress-agent.md` plus `docs/context.md`: 4,000.
- Root `README.md`: 5,000.

A change that would exceed a limit first removes or moves an equal amount, or raises the limit as an explicit, recorded design decision. Prefer removing a rule to compressing its wording; keep short, complete sentences. Before you delete a rule, name the scenario that would catch its loss, or add one.

The routine base is `AGENTS.md` plus the record and context. A rule belongs there only if most sessions need it. A procedure belongs in a playbook, a definition in the reference, and anything used on request in `docs/optional/`.

## Versions and changelog

Releases are tagged `v<major>.<minor>.<patch>` on the default branch after the merge is verified. Until 1.0, a minor version may move paths or change defaults. Every release adds its [changelog](CHANGELOG.md) entry in the same pull request: what changes for agents and for humans, every moved path or anchor with its new home, and each behavior change that an adopter must review. Creating a tag or a host release needs the owner's authority.

Adopters pin a tag. The tag is this repository's release receipt.

## Clean release inventory

Classify the exact tree, including unexpected additions:

- `LICENSE`: the framework's MIT licence. Generated and adopting projects keep it as `docs/FRAMEWORK-LICENSE`.
- `README.md`: the landing page. What the framework is, the five steps, the kickoff prompt and links. No maintainer task and no project state.
- `AGENTS.md`, `docs/README.md`, `docs/playbooks/`: reusable rules, reference and procedures.
- `docs/guide.md`: the human guide with the adoption prompt and glossary.
- `docs/progress.md` and `docs/progress-agent.md`: neutral starter briefing and record with the matching revision `starter-1`. No workstream, scope, candidate, check or acceptance.
- `docs/context.md`: starter structure with unknown facts explicit, the agreement not established, the framework source set and the adopted version `Not recorded yet`.
- `docs/roadmap.md`, `docs/techdebt.md`: neutral structures without upstream commitments.
- `docs/workstreams/`: scaffold, conventions and archive index only. No active or archived bundle.
- `docs/ops/`: runbook index, adoption guide, application experience and fictional checkpoint examples. No project-specific deployment facts.
- `docs/optional/`: optional index, Project Blueprint contract with its neutral renderer template, and the loop specification. No generated `docs/project-blueprint.html`.
- `docs/security/`, `docs/old/`: reusable guidance only.
- `docs/upstream/`: this procedure, the scenarios and the changelog.

Maintainer tasks, candidates, approvals, review reports and dated workstreams stay recoverable in commits and pull request evidence, not in the released tree.

## Commit attribution in this repository

Codex-created commits use the author `Codex <codex@local.invalid>`. Other agents use their tool's default attribution. The configured committer, signing and credentials are preserved.

## GitHub configuration: separate owner action

These are recommended settings, not controls that this document enforces:

- After a clean release is merged, the owner can enable **Template repository** and verify that **Use this template** is offered.
- Protect the default branch with a pull request requirement and block force pushes and deletion. Add required reviewers or checks only for a concrete need.
- Changing repository settings needs its own permission.

Generating a project from the template copies the default branch only and starts an independent history; **Include all branches** would copy development state. Cloning or forking keeps upstream history. Existing applications adopt selected content and keep their own history.

Official references, checked 2026-09-25: [create from a template](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template) and [configure a template repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-template-repository). They document GitHub behavior; they do not prove this repository's settings or a completed generation test.
