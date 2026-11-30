# Changelog

Versions of the framework. An application records the version it adopted in its `docs/context.md`. Each entry says what changes for an existing project, so an update can be planned from this page.

## Unreleased

Proposed as the first tagged release. Paths and anchors moved; read "Review before updating".

### For agents

- `AGENTS.md` is now the complete contract for routine work. `docs/README.md` became a reference that is read by section. Five playbooks in `docs/playbooks/` hold the procedures: plan, build, publish, checkpoint, close.
- New rule: tracked documents record decisions and revision-bound observations. They never state whether work is pushed, merged or deployed.
- Release state lives in release receipts: by default an annotated `live-<date>` tag on the released commit. No commit announces a release.
- The checkpoint message may end with a `Status now:` line that is not saved. The rest still equals the saved briefing.
- Workstream records use root-relative links, so archiving needs no link rewriting.
- Commit attribution is no longer tied to one tool; a project records its own policy in context.
- Sub-agents are routine. The earlier rule allowed delegation only when it was "permitted"; that gate is gone. A sub-agent adds no authority, and its report is reported evidence.

### For humans

- The README is a landing page with a shorter kickoff prompt. The new `docs/guide.md` explains the steps, what to say, the permissions and the vocabulary, and holds the adoption prompt.
- The framework is licensed under MIT. A project keeps the notice as `docs/FRAMEWORK-LICENSE`; its own licence stays its own choice.
- Framework provenance moved from the product README to `docs/context.md`. The framework no longer requires anything in a product's README.

### Review before updating

- Default agreement: a draft pull request for the workstream branch is now routine. Deploying to a test environment is routine only when the agreement names that environment. An existing agreement is never widened by an update; these defaults apply to new agreements.
- Kickoff prompt: it now asks the agent to show the plan before building. The previous prompt authorized direct execution.
- Closeout: `progress.md`, the roadmap and the archived record no longer carry "delivery pending" wording. They state the accepted candidate and the release plan.
- Statuses: `Completed` is the normal end. `Awaiting release approval` and `Released` remain valid for existing records and for projects that keep a workstream open through deployment.
- The execution and review loop is gone. Remove `Loop control` lines from records. If a project ever recorded a loop grant, close it with the human first.
- Legacy empty anchors were removed from the README and the reference.

### Removed

- The optional execution and review loop (`autonomous-review-loop.md`). It specified a controller that was never built, permitted only manual relay between two named tools, and was never run. Review by sub-agents inside one session covers the same need.
- The source note with its tool-specific link, and the tool-specific references in the adoption guide.
- The fictional exchange in the adoption guide; the checkpoint examples cover it.
- The "sprint" definition and the name of the writing style. The rules themselves remain.
- The detailed delivery-state vocabulary. A release has a receipt, marked verified or reported, or it has none.

### Moved

From `docs/README.md`:

- `#start-here`, `#documentation-layers`, `#document-map`: `AGENTS.md`.
- `#instruction-authority-and-evidence`: `docs/README.md#sources-of-permission`.
- `#human-coordinated-collaboration`: `docs/README.md#collaboration-and-handoff`.
- `#interaction-contract`: `docs/README.md#communication`.
- `#optional-visual-explanations`: `docs/optional/README.md#visual-explanations`.
- `#optional-project-blueprint`: `docs/optional/project-blueprint.md`.
- `#human-identity-and-controls`: `docs/README.md#human-controls`.
- `#task-request-shape`, `#normal-relay-and-project-switching`: `docs/README.md#handoff-and-resumption`.
- `#quick-change`, `#standard-workstream`, `#high-risk-workstream`: `docs/README.md#work-classes`.
- `#executable-work-packages`: `docs/playbooks/plan.md` and `docs/playbooks/build.md`.
- `#optional-execution-and-review-loop`, `#run-authorization`, `#review-and-stopping-invariants`: removed with the loop.
- `#publication-and-recovery`, `#review-publication`, `#commit-attribution`: `docs/playbooks/publish.md`.
- `#workstream-statuses-and-gates`: `docs/README.md#statuses`.
- `#verification-and-user-validation`: `docs/README.md#check-results` and `docs/playbooks/build.md`.
- `#checkpoint-briefing`: `docs/playbooks/checkpoint.md`.
- `#internal-review-and-delegation`: `docs/README.md#sub-agents-and-review`.
- `#durable-documentation-rules`, `#automation-threshold`: `docs/README.md#documentation-rules`.
- `#closing-and-archiving-a-workstream`: `docs/playbooks/close.md`.
- `#source-note`: `docs/ops/adopt-framework.md#activating-updated-guidance`.

Unchanged anchors in `docs/README.md`: `#standing-working-agreement`, `#approval-scope`, `#evidence-labels`, `#work-classes`, `#live-document-contracts`, `#handoff-and-resumption`.

Other paths:

- `docs/workstreams/README.md#starting-a-workstream`: `docs/playbooks/plan.md`.
- `docs/workstreams/README.md#before-archiving`: `docs/playbooks/close.md`.
- `docs/workstreams/README.md#archive-convention`: `docs/workstreams/README.md#layout`.
- `docs/ops/maintain-template.md`: `docs/upstream/maintain-template.md`. Applications do not keep it.
- `docs/ops/project-blueprint.md`, `docs/ops/project-blueprint-template.html`: `docs/optional/`.
- `docs/ops/autonomous-review-loop.md`: removed.
- `README.md#framework-provenance`: `docs/context.md#framework-provenance-and-local-decisions`.
- `README.md#add-to-or-update-an-existing-project`: `docs/guide.md#adopt-or-update`.

## Earlier history

Before version tags, a change was released by merging its pull request into `main`:

- 2026-11-08, pull request 10: compact decision briefings and autonomous work packages.
- 2026-11-07, pull request 9: standing working agreements and autonomous work packages.
- 2026-10-27, pull request 8: simpler workstream storage and closeout.
- 2026-10-07, pull request 7: optional Project Blueprint.
- 2026-10-03, pull requests 4 to 6: clearer communication, framework provenance and adaptive adoption.
- 2026-09-26, pull request 3: reduced routine reading.
- 2026-09-25, pull request 2: neutral solo-first template.
- 2026-09-24, pull request 1: restored accepted baseline.
