# Document Contracts

What each project document holds. Open this page only when you are unsure what belongs in one of them.

## `progress-agent.md`

One active record holds the key, goal, scope, authority, restrictions, state, next action, plan, criteria, evidence, risks and open decisions. Use `docs/framework/workstream-template.md`. Update after plans, decisions, material changes, checks, feedback and closeout. Tick completed work only. Supporting files grant no authority.

Both record and context allow 7,800 bytes each. Count the complete UTF-8 file after converting CRLF to LF, including comments and whitespace. Remove setup hints after initialization. Never truncate. Keep the next action, authority and current restrictions visible. Move settled detail, long evidence and necessary exact quotations to project documents or the workspace and link by stable heading.

## `progress.md`

The saved briefing for the human, derived from the record with the checkpoint playbook. Neither file grants authority by its wording. After closeout it keeps the last outcome and its archive link; an established project never returns to the first-use invitation.

## `context.md`

Durable verified facts: purpose, architecture, runtime, data and trust boundaries, contracts, build and release procedure, how the human tries a result, constraints, the standing agreement and the framework version. Update a fact when it changes. Reusable commands live in runbooks; current work lives in the record. Unknown facts stay unknown.

## `roadmap.md`

Human-owned direction, not implementation authority. Keep outcomes and their exit evidence; tasks stay in the record. Update it when priorities change or work closes. Completed outcomes link their archive. Invent no dates, metrics or commitments.

## `techdebt.md`

Only verified problems that the human accepts and postpones. Each entry keeps a stable ID, area, date, problem and impact, accepted remedy, reason for postponement, revisit trigger, evidence, dependencies and cautions. States are Deferred, Promoted, Resolved, Rejected and Superseded. Promotion needs scoped planning and checks; revalidate an item before you work on it. Debt grants no implementation authority.

## Runbooks and security documents

The framework ships none. A project keeps its reusable deployment, recovery, maintenance and incident procedures in `docs/ops/`, and its trust boundaries, access inventories and secret contracts in `docs/security/`. Create a file when there is something to store.

A runbook has only the sections it needs: purpose and scope; preconditions, access boundary and required authorization; safety checks and exact target identification; the procedure, with placeholders instead of credentials or personal machine details; expected output or health evidence; failure handling and escalation; rollback or recovery; the last verification date and its source.

- Store each reusable procedure once and link to it elsewhere.
- Separate test and live steps when their authority or risk differs. Name each environment the way context names it.
- A release runbook ends with the checks to run and the release receipt.
- Never imply that an example command is safe for every environment. Verify exact targets before a migration, reset, restore, deletion or broad file operation.
- Update a runbook in the same change as the behavior it documents.

For security documents, derive every claim from current code, configuration, infrastructure, tests and observed behavior. Name a secret only where the name is a configuration contract, and never record a value. Distinguish authentication, authorization, tenant ownership, network placement and encryption; one does not prove another. Record a verified gap and its present impact in the active workstream, and in the debt register when its remedy is accepted but postponed.

## Documentation rules

One maintained home per rule, procedure and fact; link instead of copying. Use clear headings, short prose, lists and `Label: value` lines, with no Markdown tables and no unrelated bulk cleanup. Store no secrets, sensitive payloads, raw production logs or unnecessary machine and personal details.

Keep only project facts, constraints, decisions, brief reasons and open questions. Omit transcripts, private deliberation and code copies. Use stable headings. Update records with affected changes and remove duplication without losing evidence. Bind uncommitted results to a complete snapshot.

Add automation or infrastructure only for a concrete requirement, a credible risk or an observed recurring cost. Existing checks come first.
