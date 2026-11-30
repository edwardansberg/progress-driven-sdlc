The framework is restructured on its own branch and is ready for your review. A routine session now starts with about 9 KB of required reading instead of 43 KB, each of your five working steps has a one-page playbook, and closeout documents can no longer go stale at merge or release, because release state now lives in `live-*` tags instead of files. Links, sizes and a 16-scenario walk passed, but these are document checks by the agent that wrote the changes; no live session has tried the new rules yet. Please review the candidate, starting with [AGENTS.md](/AGENTS.md), the [close playbook](/docs/playbooks/close.md) and the [README](/README.md), check the four changed defaults listed in the [changelog](/docs/upstream/CHANGELOG.md#review-before-updating), and answer the two separate decisions below.

1. **Licence.** No licence file was added, because the choice is yours. Choose one:
   - **MIT No Attribution — recommended.** Anyone may reuse the template, and projects generated from it need not carry a notice. This is a practical recommendation, not legal advice.
   - **MIT.** The same freedom, but every copy must keep your copyright notice, including each generated project.
   - **CC BY 4.0.** Common for documentation and requires credit; it fits the HTML renderer code less well.
2. **Publication.** Choose one:
   - **Push the branch and open a draft pull request — recommended.** You can read the full diff on GitHub; the main version does not change.
   - **Keep it local** while you review the files here.

Source: [work record](/docs/progress-agent.md), candidate-1.
