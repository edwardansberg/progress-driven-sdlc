# Operations Runbooks

Store reusable deployment, recovery, maintenance, observability and incident procedures here. Current work belongs in `docs/progress-agent.md`; durable system facts belong in `docs/context.md`.

## References

- [Adopt or update the framework](adopt-framework.md): first session in a new project, adoption into an existing project, framework updates and session setup.
- [Application experience](application-experience.md): the first working slice, navigation, truthful status and accessible controls. Read it for a new interactive application or a scoped interaction change, not for unrelated coding work.
- [Checkpoint examples](checkpoint-examples.md): fictional briefings for planning, progress, a failed check, human validation and closeout. The [checkpoint playbook](../playbooks/checkpoint.md) owns the rules.

## Runbook shape

A runbook contains only the sections it needs, normally:

- Purpose and scope.
- Preconditions, access boundary and required authorization.
- Safety checks and exact target identification.
- Procedure, with placeholders instead of credentials or personal machine details.
- Expected output or health evidence.
- Failure handling and escalation.
- Rollback or recovery.
- Last verification date and evidence source.

## Rules

- Store each reusable procedure once and link to it elsewhere.
- Separate test and live steps when their authority or risk differs. Name each environment the way [context](../context.md) names it.
- A release runbook ends with the checks to run and the [release receipt](../playbooks/close.md#release-receipts).
- Never imply that an example command is safe for every environment.
- Verify exact targets before a migration, reset, restore, deletion or broad file operation.
- Do not store secret values, raw production logs, private addresses or personal key names.
- Update a runbook in the same workstream as the operational behavior it documents.
