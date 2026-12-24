# Evidence and Records

Open this page only when you need the exact form of a label, a check result or the records rule.

## Evidence labels

Use `Verified current behavior`, `Chosen target behavior`, `Inference requiring validation` and `Open decision`. Tie important claims to their source, revision and environment. Source, tests, configuration and runtime each establish their own facts, and none of them establishes permission. A checkout and a deployed system can differ.

## Check results

Record Check, Basis, Scope (revision and environment), Result and Limitations. Keep the goal or independent reference and the predeclared expectation and failure condition as the basis. Check beyond the reference. A whole-body walk fails with frozen arms even if every leg measure passes. A document walkthrough proves neither behavior nor usability. Human checks need human evidence.

- Passed or Failed requires a valid observation against the original criterion.
- Pending means waiting or unknown. Inspect before repeating or stopping a job. Cancelled requires confirmed cancellation. Skipped means deliberately omitted.
- Not measurable here means no valid reading. Name the missing condition and retest trigger.
- Withdraw invalid evidence with a reason. Retain the original entry, exclude it from decisions and reopen affected checks.

Only Passed satisfies a required check at its milestone. Never lower a threshold retrospectively. Record an exception separately with who accepted what, when and for which revision. Keep the original result and all mandatory gates.

For example, visible motion passes the prototype. At 10 FPS against a 12 FPS release requirement, record prototype Passed and performance Failed. Development continues. Release is blocked. Retest after tuning. A hidden display gives no valid rate. Retest with the display visible.

## Records and status

Repository documents record decisions and observations. Each is tied to the revision, environment and date it concerns, so it stays true: "Smoke checks passed on TEST for `abc1234`, 2026-11-30."

Ask Git or the host for current status. Never store it in a record.

- Pushed: `git status -sb` and `git log origin/<branch>..HEAD`.
- Pull request and merge: the host, for example `gh pr view`, or `git branch --merged`.
- Released: the newest release receipt, then `git log <receipt>..origin/<default branch>` for accepted work that is not live yet.

A dated release observation with a commit and receipt stays true. A claim about what is live now expires.

A record names the commit it describes, never the commit that will contain it. A checkpoint message may end with a live status line; that line is not saved.
