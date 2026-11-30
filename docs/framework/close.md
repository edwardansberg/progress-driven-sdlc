# Close and Release

Read when the human accepts a result, or when work is cancelled, rejected or superseded. Definitions are in the [reference](reference.md).

Default order: accept, close out on the workstream branch, merge, release, receipt. The default branch then never holds unfinished work, and the release is exactly the commit that was reviewed and merged.

## 1. Confirm the outcome

Successful closeout needs the human's actual acceptance of an identified candidate, and every required check Passed. A Failed required check blocks it. Pending and Skipped never count as Passed. Acceptance covers the final cumulative candidate; it need not repeat superseded checklists.

A human who wants to see live behavior before calling the work finished accepts the candidate for release. The live checks then belong to the release plan, and a failure is handled as a failed release.

For Cancelled, Rejected or Superseded work, record the human's decision, the unfinished work and the retained evidence. Do not present it as success.

## 2. Close out on the workstream branch

1. Finish the record: outcome, human reference, accepted candidate commit, all check results with their limits, and follow-ups. Add the closeout lines from the [scaffold](workstream-template.md), including the release plan: target environment, who releases, and the checks to run afterwards. If nothing is deployed in this project, write that instead. If nobody is named to release, resolve that with the human before you archive.
2. Update the roadmap with confirmed direction and the debt register with accepted postponements only. Link this workstream's archive from them.
3. Sort the supporting files: retain, promote to a maintained home, or remove with permission. Nothing that runs may depend on the archive: check imports, pipelines, deployment commands and runbooks.
4. Archive. Move the record to `docs/workstreams/archive/<year>/<YYYY-MM-DD>-<key>/workstream.md` and move the workspace into the same directory. Use the real closure date and never overwrite an existing path. Preserve the record as it is; do not condense it.
5. Fix links. [Root-relative links](workstreams.md#links) survive the move. Rewrite the record's links into its own workspace, then check every link in the bundle from its new location.
6. Reset `docs/progress-agent.md` to `No active workstream` with the last outcome, its accepted candidate and the archive link. Write the closing briefing.
7. [Publish](publish.md) and send the [checkpoint](checkpoint.md).

Write the closeout so that it stays true after the merge and the release. State what was accepted and what the release plan is. Do not state that the merge or the release has not happened yet.

## 3. Merge

Merge only with the human's explicit authority and with required checks satisfied. If the default branch moved, update the workstream branch and recheck what the change affects. Use the project's merge method and never bypass branch protection. Afterwards, verify that the default branch contains the closeout.

If a merge triggers an automatic deployment, the merge is the release: get release authority first.

## 4. Release

1. Confirm the human's authority for this release and this environment.
2. Identify the exact commit: the merged commit on the default branch that contains the accepted work.
3. Name the rollback target before you deploy: normally the commit of the newest release receipt. Tell the human when there is none.
4. Deploy that commit with the project's runbook in `docs/ops/`, from a clean checkout or the project's pipeline. Never deploy from a working folder with local changes.
5. Run the checks from the release plan.
6. Record the receipt below and report the result to the human.

## Release receipts

A release receipt marks the exact commit that was released and verified. It is the only record of release state; no tracked file repeats it.

- Default form: an annotated Git tag `live-<YYYY-MM-DD>` on the released commit, pushed to the origin. Add `.2`, `.3` for further releases on the same day.
- Message: environment; who deployed and who verified; the checks and their results; the workstream key or archive path. Write "reported by" for a check you did not run yourself.
- A project that already uses version tags, host releases or a deployment record keeps that convention. [Context](../context.md) names the one convention in use. A project without Git uses a dated entry in the record that context names.
- Before the first receipt, check whether tags trigger pipelines in this repository.
- Creating and pushing the receipt belongs to the release authority; it needs no extra approval.

To read release state: `git tag --list "live-*" --sort=-creatordate` shows the receipts, and `git log <newest receipt>..origin/<default branch>` shows accepted work that is not live.

No commit follows a release only to announce it. A failed or rolled-back release gets no receipt: report it at once, get authority for the rollback or fix, and record what happened in the follow-up workstream. Do not rewrite the closed one.

## Variations

- Nothing to deploy. Steps 1 to 3 are the whole procedure.
- The human merges or releases themselves. Give them the exact commit, the rollback target and the checks, then record the receipt from what they report, marked as reported.
