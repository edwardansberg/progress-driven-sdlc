# Checkpoint Briefing Examples

These fictional snapshots illustrate the [checkpoint playbook](../playbooks/checkpoint.md). Read them when a concrete example helps. They are not live project state, not permission and not a second template. The source lines name imaginary records.

Each example shows the saved briefing. Where a `Status now:` line follows, it belongs to the message only and is never saved. The planning and implementation examples are updates during an active session; they are not reasons to end it and not promises of background work.

## Planning: choose a business rule

Planning has identified one open rule before customers can move bookings without calling reception. The current screen gives no cutoff, but the staff schedule reserves two hours for preparation. Choose one of the alternatives below; independent navigation investigation continues while this decision is pending.

1. **Stop changes two hours before class — recommended.** This protects the preparation time in the staff schedule. Customers lose late flexibility and would need to contact reception after the cutoff.
2. **Allow changes until class starts.** Customers retain more flexibility, but staff must handle changes during preparation. Choose this if that disruption is acceptable.

Source: Fictional booking work record, plan-2.

## Implementation: a useful milestone

Staff can now reopen a saved pickup without re-entering its items; the printing connection is still being implemented. Sample-order checks passed for saving, reopening and quantities. The warehouse printer and staff experience remain untested. No decision is needed now; I am continuing the authorized printing work and checks before requesting review.

Source: Fictional packing work record, build-3.

## Failed verification: early handoff

The membership export is not ready for review: a name containing a comma became two columns. The required check failed; original member records are unchanged. Tool access ended before the correction, and the saved record contains the reproduction, the local patch and the remaining checks. Resume this task when access returns so the agent can fix and recheck it under the existing agreement; no background work is running.

Source: Fictional export work record, build-4, with resumption details.

Status now: local only; nothing was pushed.

## Human validation: ready to try

Repeated clicks now reuse one report job, and the candidate is Ready for user validation. Duplicate-request and error-recovery checks passed on the test version, but the waiting message still needs your team's review. Try repeated clicks and the waiting message in the test version, then accept the result or describe the needed correction. Going live needs your separate approval.

Source: Fictional report work record, candidate-5.

Status now: pushed; draft pull request updated; not merged; latest release receipt is `live-2026-03-02`, without this work.

## Closeout: accepted, release planned

You accepted the corrected hours and mobile layout, and the work is Completed and archived. The release plan is one deployment to live by the release owner, followed by a check of the published hours and the mobile layout. Say "merge it" when you want this in the main version; going live is a separate word from you.

Source: Fictional opening-hours archive, close-6.

Status now: pushed; pull request updated; not merged; live is unchanged.
