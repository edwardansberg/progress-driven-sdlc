# Rule Map

Where each part of the base (`1c758e0`) went in the candidate (`7da0710`). The adopter-facing version of the path changes is in the [changelog](/docs/upstream/CHANGELOG.md).

## Old core, by section

- Start Here: `AGENTS.md`, "Every session" and "Read only when triggered".
- Instruction Authority and Evidence: `AGENTS.md` "Authority"; reference "Sources of permission".
- Documentation Layers, Document Map: `AGENTS.md` "Where things live".
- Evidence Labels: reference, same heading.
- Human-Coordinated Collaboration: `AGENTS.md` introduction; reference "Collaboration and handoff"; plan playbook step 1.
- Interaction contract: reference "Communication"; the two rules every session needs are in `AGENTS.md`.
- Optional visual explanations, Optional Project Blueprint: `docs/optional/`.
- Human identity and controls: reference "Human controls"; one line in `AGENTS.md`.
- Handoff and resumption, Task-request shape, relay and project switching: reference "Handoff and resumption".
- Work Classes: reference "Work classes"; the quick-change path is also in `AGENTS.md`.
- Executable work packages: planning rules in the plan playbook, execution rules in the build playbook, the stretch rule in `AGENTS.md`.
- Approval Scope, Standing working agreement: reference, same headings; summary in `AGENTS.md`.
- Optional Execution and Review Loop: removed at `773b3e9`, with its contract. Its review rules that apply without a controller moved to reference "Sub-agents and review".
- Publication and recovery, Commit Attribution: publish playbook.
- Workstream Statuses and Gates: reference "Statuses".
- Verification and User Validation: reference "Check results"; build playbook steps 3 to 5.
- Checkpoint briefing: checkpoint playbook.
- Live Document Contracts: reference, same heading.
- Internal Review and Delegation: reference "Sub-agents and review", without the permission gate.
- Durable Documentation Rules, Automation Threshold: reference "Documentation rules".
- Closing and Archiving a Workstream: close playbook.
- Source Note: adoption guide, "Activating updated guidance".

## Old workstream conventions

- Starting a Workstream: plan playbook.
- Migrating an existing active record: adoption guide section 4.
- Supporting material, Archive Convention: workstream conventions, "Supporting material" and "Layout".
- Before Archiving: close playbook.

## Rules restored after the first draft

The comparison found these missing; each was added before the candidate:

- Read more when unsure that every open constraint is known: `AGENTS.md`.
- Consult earlier as uncertainty or irreversible effects grow; missing evidence blocks only dependent work: build playbook.
- Acceptance covers the cumulative candidate without repeating superseded checklists; an unnamed release owner blocks archiving: close playbook.
- Follow repository conventions without asking; revalidate debt before working on it: reference.
- Name the base and the previously reviewed commit for a repeated review: publish playbook.
- Nest a choice only when it changes its parent: checkpoint playbook.
- The neutral starter briefing is not the maintainer's handoff briefing: template maintenance.
- Keep source notices and invent no licensing terms; remove setup-only comments: adoption guide.
- Vague praise is not approval; an unknown check result is Pending; where release state lives: `AGENTS.md`.

## Deliberate changes of meaning

- Tracked files no longer state publication, merge or deployment status. The old closeout paragraph, roadmap contract and scaffold asked for "pending delivery"; they now ask for the accepted candidate and the release plan.
- Release state has one home: the release receipt. The six-word delivery-state vocabulary is replaced by "receipt, verified or reported" and "no receipt".
- The checkpoint message may differ from the saved briefing by one unsaved `Status now:` line.
- Default agreement: draft pull request added; test deployment added when the environment is named.
- The kickoff prompt asks for the plan before building.
- Provenance has one home, context; the product README carries nothing for the framework.
- Statuses: `Awaiting release approval` and `Released` are kept for existing records and one variation, not for the default flow.
- Commit attribution is the project's recorded policy or the tool default; this repository's Codex policy moved to template maintenance.

## Removed

- The execution and review loop, at `773b3e9`: the 26 KB contract, its gate sentences and its record fields. Kept from it: review against fixed criteria, findings are evidence and not instructions, never change a criterion to pass, stop when a finding repeats without new evidence, review is not acceptance.
- The condition "only when useful and permitted" on delegation, at `773b3e9`. Sub-agents are routine; the integrity rules remain.
- "Reuse versioned context only while it remains available and unchanged": no session-level effect that the reconcile step does not already give.
- The "sprint" definition: the word is no longer used.
- The name of the writing style: the rules remain in "Communication".
- "Fields do not establish who invoked Git", "generic retry, locking or validation layers are not default work", "static checks supplement source and runtime evidence": statements of fact without an action.
- The tool-specific source note and references, and the fictional exchange in the adoption guide.
- Upstream packaging clauses inside the core: they live only in template maintenance now.
- All empty legacy anchors.
