# Plan

Read when you start a workstream, or re-plan one. Definitions are in the [reference](../README.md). A quick change needs none of this.

## 1. Inspect before you create anything

Inspect current authority, the repository, branch, HEAD, other worktrees and uncommitted work. Resume compatible work. Ask the human before you displace unrelated unfinished work.

Before you propose building something, consider a process change, an existing capability, a smaller intervention, or not building at all. Do not manufacture baseline measurements.

For a new interactive application or a scoped interface redesign, read [application experience](../ops/application-experience.md) before you plan the first slice.

## 2. Name and branch

1. Choose a stable key with a type prefix: `feat-add-friends-button`, `fix-landing-page-latency`, `chore-remove-stale-documentation`. Use lower-case letters, numbers and hyphens.
2. Create or resume one development branch or worktree for this work. Its name contains the key, optionally under a prefix such as `dev/`. Never use the default branch.
3. Inspect uncommitted work and ownership before you switch. Never overwrite a branch or directory and never combine unrelated work. Resolve a name collision with a distinct key.

A project without Git needs no invented branch and no Git setup. Creating a branch grants no right to merge or deploy.

## 3. Record the workstream

Fill the [scaffold](../workstreams/WORKSTREAM_TEMPLATE.md) into `docs/progress-agent.md`. Remove the prompts and sections you do not need. Create the workspace `docs/workstreams/active/<key>/` only when [supporting files](../workstreams/README.md#supporting-material) exist.

Record the human's request, the outcome it authorizes and whether it allows direct execution. Link the [standing agreement](../context.md#standing-working-agreement); do not copy it.

## 4. Write the plan

Write for two readers.

For the human: the outcome, constraints, material choices, observable acceptance criteria and the points where they review. The human may read the plan but does not write it and does not approve each internal step.

For the agent: dependencies, implementation slices, checks, recovery and publication points, and the precise next action.

- Detail the next work more than distant work.
- Name the evidence that will show each package is complete.
- List the important assumptions and a cheap early test for each.
- Where the approach is uncertain, name the alternative and the condition for switching or for consulting the human.
- Investigate foreseeable blockers and business choices before the work that depends on them.
- Scale the plan to the risk. A routine fix needs no branching analysis.

For a consequential business, security, data, compatibility or cost choice, present the evidence and a recommendation before you cross that line. A recommendation, a roadmap entry or an unanswered question grants nothing.

## 5. Publish the plan and ask

[Publish](publish.md) the plan on the workstream branch and open its draft pull request if the agreement covers that. Then send a [checkpoint](checkpoint.md).

- Direct execution was requested: set Implementing and continue with [build](build.md).
- Otherwise: set Awaiting plan approval and wait.

Revising a technical plan inside the authorized scope is not a new approval gate. A change of scope still needs the human.
