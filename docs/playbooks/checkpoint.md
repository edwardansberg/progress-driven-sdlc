# Checkpoint

Read when you report to the human at a review point, a decision, a handoff or the end of a session's work. Short progress notes during work need none of this; they are not approval requests and not stopping points.

## The briefing

Start with one paragraph of 2–4 short, complete sentences. Together they say:

- the practical outcome or obstacle, and where the work stands in its lifecycle;
- what verification establishes, and what is still uncertain;
- the specific next human review, decision or action, or that none is needed.

Describe the present situation, not the project history or each technical action. Explain the effect on users and the project before the mechanism. Keep identifiers, commands and detailed results in the linked record unless the decision needs them.

## Options

Add numbered options only for a real choice, normally no more than four.

- Say whether they are alternatives or separate decisions that each need an answer.
- Give each a short action label and its consequence: one sentence, or up to four when tradeoffs need them.
- Recommend one when evidence supports it, with the deciding reason.
- Keep essential consequences visible, not behind links. Nest a choice only when it changes its parent.
- Leave out questions the agent can settle. For a single necessary action, state it directly; do not invent a menu.

## Tone and limits

Use no scores, banners, invented percentages, theatrical language or pressure to approve. Brevity must never hide incomplete work or a risk. Explain more for safety, informed authorization or a sound decision, and whenever the human asks.

This format covers operational checkpoints and handoffs. It does not shorten requested explanations, research, specifications, code, execution records, machine-readable exchanges or essential incident, security and data-loss warnings. A short cover may accompany such material and never replaces it.

## Save, then send

1. Bring the work record up to date first: actual work, evidence, authority, status and state revision.
2. Save the complete briefing, with its options, in `docs/progress.md`. End it with a source line that names the record and its revision.
3. Compare the briefing with the record: status, qualifications, risks, pending decisions and next owner must agree.
4. [Publish](publish.md) if the agreement covers it.
5. Send the saved text as your message.

After the saved text, the message may end with one line that starts with `Status now:` and gives what Git and the host report at that moment: local only or pushed, the pull request's state, merged or not, the latest release receipt. Do not save that line; it expires, and [tracked files never hold such status](../README.md#records-and-status).

Apart from that line, the message and the saved briefing match in text, choices, facts, limits and next action. Link formatting may differ where the transport needs it.

- A material result arrives after saving: refresh the record and the briefing before you send.
- Saving fails or access is read-only: label the message an unsaved briefing and say why.
- You find a stale briefing: reconcile it before any consequential action, and never read broader authority into it.

Ordinary answers, explanations and research do not replace the saved briefing. [Examples](../ops/checkpoint-examples.md) show the format with fictional projects.
