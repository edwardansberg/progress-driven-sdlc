# Work Classes and Statuses

Open this page only when you must classify work or name a status that the playbooks do not settle.

## Work classes

Classify by consequence and uncertainty, not by file count. Every safeguard, document and check must serve an acceptance criterion, a credible risk or a project rule. Brevity is not a security waiver.

- Quick change: isolated, clear, reversible and low risk. Inspect, change, verify, report. A typo needs no branch ceremony and no scaffold. [AGENTS.md](../../AGENTS.md#how-work-moves) lists the work that this shortcut never covers.
- Standard workstream: investigate and record a bounded plan first. Stop at Awaiting plan approval unless the human asked for direct execution. Finish at Ready for user validation with the limits visible.
- High-risk workstream: the standard flow for schema and live data, security and privacy, billing, infrastructure, destructive effects, production behavior or broad architecture. Add the migration, recovery, rollout, observability and specialist checks that apply. Leave out sections that do not apply.

## Statuses

Direct execution skips the approval wait. Authorized fixes return to Implementing. Material changes need new approval. Pause keeps work open.

- `No active workstream`: no development is active.
- `Planning`: investigating and preparing the plan.
- `Awaiting plan approval`: the implementation scope is waiting for the human.
- `Implementing`: authorized development, fixes or agreed verification.
- `Ready for user validation`: an identified result is waiting for human acceptance.
- `Completed`: the human accepted the development and it is documented.
- `Blocked`: human input or an external change is needed.
- `Cancelled`, `Rejected`, `Superseded`: the work was stopped, declined or replaced on purpose.

Keep development state separate from check outcomes (`evidence.md`), owner decisions and release receipts. Cancelling one run leaves the goal open. Preserve old statuses and agreed gates.
