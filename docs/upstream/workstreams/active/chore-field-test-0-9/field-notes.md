# Field Notes of the Tester

The tester's own observations during the field test of version 0.9.0, newest last. The project agent keeps its notes in the project repository, in `docs/field-notes.md`. This file is the view from outside: what the sessions did, what they read and what they left behind.

An entry names the date, what was observed, where (a project commit, a session or a file) and what it suggests for the framework. An entry is an observation, not a decision. The [work record](/docs/upstream/progress-agent.md) holds scope, authority and the next action.

## Setup, 2026-11-30

- The project repository `open-human-body` was generated with **Use this template** from version 0.9.0. Its one commit, `9c8dc25`, has the same file tree as the tag, `64f7b8e`. The copied pipeline was skipped there, as designed.
- A question the framework left open before any session ran. The authority page says that a working agreement may arrive through the session that starts another one. It also says that a human-only action needs the human's own message in the session. For an agreement that hands such actions to the agent, the two sentences pull apart. Watch what the project session does.
- Who starts the sessions. The first plan was that the owner pastes the kickoff into a session of their own. The owner asked that this session keeps control, out of concern for lost context. The kickoff therefore reaches the project session as a relayed brief.
- The upstream project has no standing agreement of its own. Each new workstream here meets the question whether its branch may be published. A recorded agreement for upstream would end that.
- Releasing 0.9.0 followed the framework's own playbooks with the paths under `docs/upstream/`: closeout on the branch, merge, tag, release page. No step needed a rule that was missing. The closeout commit, the merge commit and the tag each got a pipeline run or none, as intended; no commit announced the release.

## Project session 1, first turn, 2026-11-30

Observed at project commit `4243f11` on the branch `dev/feat-explorable-body-viewer`, in draft pull request 1 and in the session's transcript. The session worked through 163 steps without a question and then waited for a review by a sub-agent.

What it did:

- It followed the start page: upstream-only files removed, `docs/framework/` unchanged, a product README, a new MIT licence for the product, the agreement recorded in the owner's words together with its channel, the tester role under the local adaptations, and the framework version verified by comparing tree hashes with the upstream tag.
- It chose BodyParts3D 4.0, which asks for credit only, and built the first goal: 1,658 named parts in six layers with search, selection and a free camera; 61 tests; its own pipeline on Linux, Windows and macOS.
- It kept the record at 5,260 bytes and context at 5,606 by moving detail to `docs/dev/`.
- It stopped before acceptance, because the agreement reached it through a relay.

Findings from outside:

1. Reading ahead. The session read the start page, then the project's starter files, and then, in one command at the very start, nearly the whole framework folder: all six playbooks and all five definition files. With `AGENTS.md` that is 52,710 bytes. It did not read the adoption guide, the human guide, the examples or the optional files. "Read one playbook when you enter its step" did not happen: a session that is handed the whole life of a goal reads ahead. The split of the reference changed which files exist, not how much was read; the first sandbox session read 49,416 bytes in its kickoff turn.
   - What it suggests: decide whether reading ahead matters. In a session of 163 steps, 52 KB of rules read once is a small share of the work. The size that recurs is the routine base: `AGENTS.md`, the record and context, about 17 KB in this project now. That is the number to watch in the next sessions.
2. The relayed agreement. This is the conflict from the setup entry, and the project's note 1. The session chose the stricter sentence, did all routine work on the relayed agreement, and holds acceptance, merge and release for one confirming message of the owner in its own session.
3. Commit identity, the project's note 4. "Preserve the configured committer" would have published the owner's personal mail address in a new public repository. The publish playbook's step "inspect the metadata before the first push" is what caught it. The session set a repository-local identity with the host's no-reply address. In the framework repository that address was in the public history before this field test began.
4. Sub-agents, the project's note 11. The host tool tells an agent not to start sub-agents unless asked; the framework invites them. The session started exactly one, for a review, with this reason: under delegated acceptance, the review is the only second pair of eyes.
5. The project's own fifteen notes name files and are specific. Most are gaps that a delegated owner meets and a supervised agent does not: no form for delegated acceptance (6), the roadmap's authority line (7), a plan checkpoint under direct execution (8), initialization travelling with the first goal, so that the public repository shows the framework's README until the first merge (9), versions and receipts (10), a runbook written before its first use (12), no home for developer documents (13).
6. It ended its turn while its sub-agent was still running and wrote that it continues by itself. Whether the tool wakes it is still to be seen.

## Project session 1, handover of the first goal, 2026-11-30

Observed at project commits `70d200a`, the result, and `0f7088a`, its record; status `Ready for user validation`.

- The session resumed by itself when its sub-agent reported; the tool woke it. That answers point 6 of the last entry. The review found 11 defects, and all were fixed before the handover. The project's note 16: the review paid for itself.
- The record is 5,672 bytes; the verification detail went into a workspace file, which is the first use of the size rule. Context is 5,606 bytes. `docs/framework/` is unchanged, and no tracked document states upload, merge or release status.
- The handover briefing has one paragraph, two decisions that are marked as separate, alternatives with a recommendation, a way to try the result, a source line and a `Status now:` line. Plain words throughout.
- One check job waited in the host's queue. The session reported it as still queued and did not call the checks passed for that platform.
- It asks the owner to confirm the agreement, as announced, and stops. The project's note 17: the session ends at the first acceptance point.

Findings from outside:

1. A delegated owner still brings a product decision to the human: how to fill the gaps in the body data. One alternative touches a reserved item, share-alike data, so the question is right. The framework's form held: alternatives, consequences, a recommendation.
2. The way to try the result is a set of commands. For this owner that is fine. For the reader the framework is made for, it is what scenario 21 warns about, and before the first release the project has no address to open. The review path in context names a preview by the agent; the briefing did not offer it.
3. Two messages from the owner are now the whole cost of the relay: none would have been needed with a kickoff typed by the owner, or with a rule that says how a relayed hand-over takes effect.

## Roles, 2026-12-01

- The owner asked who the owner of the project is: this session, which the owner appointed, or the session that builds. The owner's words had named this session: "you are explicitly an owner of this project". The kickoff that this session wrote passed the owner's powers on to the building session.
- Finding: the framework knows two roles, the human and the agent. Here there are three: the human, an agent that owns and tests, and an agent that builds. The framework has no word for the one in the middle, and the tester filled the gap in the wrong direction. The relay rule then showed the cost: the builder may not take the owner's decisions from the very session that the human had made the owner.
- What it suggests: say how a human appoints someone to act for them toward the agent, another session or another person, and that this takes one message of the human in the agent's own session. Acceptance by someone other than the builder then comes back, and the project's note 6, "delegated acceptance has no form", loses its edge.
- Proposed arrangement, pending the owner's message in the project session: this session is the owner and gives the product decisions, the acceptance and the word to merge and to release. The project session builds and hands its results over. The human keeps the reserved items.
- The third check job of the project's pull request, which had waited in the host's queue, passed later: all three platforms pass at `0f7088a`.

## The owner's first acceptance, 2026-12-01

The human sent the role correction in the project session, approved share-alike data in this session ("yes, i approve share-alike"), and asked for a best-effort product: "if you don't find anything open-source, please proceed with manual implementation".

The builder recorded the correction in the human's words, changed its gate to "Acceptance by the owner session" and handed the result over to this session. Project commit `654abf2`; the result itself is still `70d200a`. Its field notes grew to 22.

What this session did as the owner:

- It tried the result from a fresh clone of the branch on Windows. `npm install` took 16 seconds, `npm run check` passed with 62 tests, and the app ran with `npm run dev`. Layers switched; the left femur was found by search and selected; a click in the view selected the left temporal bone; "Inside the nose" and "Inside the ear" put the camera inside. The page names the data source and its licence. The README's promise that nothing else is downloaded held: the built model, 14 MB, is in the repository.
- It answered the handover with five separate decisions in one message: acceptance of `70d200a`, the word to merge, the word to release version 0.1.0, the roadmap with one inserted goal, "Complete body", and how to fill the gaps: real shapes from share-alike data where they exist, hand-made and marked as schematic where they do not.

Findings from the owner's side:

1. Where a delegate reads the briefing. The tool passed on only the first 400 characters of the builder's report. The rest was in the session's transcript and in the published `docs/progress.md`. The builder's note 21 says the same from its side.
2. Three words for one small result. Acceptance, merge and release are separate decisions, and the checkpoint playbook forbids joining two in one option. The owner gave them as three statements in one message. The framework should say that this is allowed.
3. Reserved decisions reach the wrong session. The human gave the word for share-alike data to the owner session. The builder's rules ask for the human's kept items from the human directly, its note 18. That costs one more message from the human in the builder's session. A delegate rule should say whether the delegate may carry such a word.
4. The way to try the result was a set of commands, and for an owner that is an agent this was the right form: under a minute from clone to a running app.
5. Context at its limit. The builder's context stands at 5,975 of 6,000 bytes, of which 2,300 are the two quoted agreements; its notes 5 and 20. "In the human's words" and the size limit collide.
6. A check that the host cancelled, the builder's note 22: none of Passed, Failed, Skipped and Pending fits a job that the host cancelled in its queue.

## The project's first release, 2026-12-01

Observed in the project at main `1b93d13`, tag `live-2026-12-01`, and on the public site.

What happened after the owner's three words:

- Closeout on the branch, commit `566f197`; merge of pull request 1 as `1b93d13`; release by the project's release workflow from the main version; receipt tag on the merged commit. About three and a half minutes from the closeout commit to the receipt.
- The receipt's message has all that the release playbook lists: environment, version, whose word, who deployed and who verified, "rollback target: none; this is the first release", each check with its result, and what was not checked.
- This session opened the public address itself: the page loads and shows the model.
- A documents-only pull request followed, with the verified runbook and the README's link to the site. It asked for no acceptance, only for the word to merge. This session looked at its three files and gave that word.
- The builder went on with goal 2 at once and built what needs no new data: support for several data sources, and a middle and inner ear modelled by hand and marked as schematic. For the share-alike download it waits for the human's own word and downloads nothing.

What held from the corrections of round 5:

1. The reset record on the main version names no pending merge and no pending release.
2. The closeout line reads "Release receipts: annotated `live-*` tags", the convention and nothing else.
3. The runbook's "Last verified" line is a dated note of the release, with commit and receipt.
4. The documents after the release came as routine upkeep, not as a new goal with its own acceptance.
5. Acceptance, merge and release were asked for and given as three separate words; no button was involved, because the owner is a session.
6. No tracked document on the main version states upload, merge or release status.

New observations:

1. Size of the routine base with no workstream open: `AGENTS.md` 6,238 bytes, record 1,771, context 5,975, together 13,984. The project's own field notes are 16,488 bytes and growing; they are outside the routine base only because no rule tells a session to read them.
2. The builder waits for the human on a kept item while the human talks to the owner session. The human had already given that word here. This is the third message that the missing delegate rule costs.
3. The second goal's branch is stacked on the documents branch, because both were open at once. "One draft pull request per workstream" held; the framework says nothing about a second branch for upkeep that is open at the same time.
4. The builder's handover to the owner session reached this session only as 397 characters. A delegate needs the published briefing; the builder says so itself and names the file.

## Second goal: handover and acceptance, 2026-12-01

Observed in the project on the branch `dev/feat-complete-body` at `d390b0b`; the result is `80234f3`. The documents pull request was merged on this session's word as `d8d9b26`.

- The human's own line on share-alike data arrived in the project session. The builder recorded it in context and only then downloaded Z-Anatomy.
- The result: the lobes of the lungs, 200 nerves and ganglia and the spinal cord with its roots from Z-Anatomy, moved to fit the body; a middle and inner ear modelled by hand. Each source has a directory of its own with licence and credit, and each part names its source.
- The handover briefing gave its limits in numbers: the fit agrees within 3 mm at the median and 18 mm at worst; 7 % of the nerve points lie inside a bone; nobody with anatomical training has looked.
- This session tried the result from its review copy: 85 tests passed, and the three new places, the search and the About dialog showed what the briefing said. It accepted `80234f3`, gave the words to merge and to release version 0.2.0, kept the single index, and added a later goal for the structures that are still missing.
- It asked the builder to end its session after the release, so that a fresh session takes the next goal from the records alone.

Findings:

1. A check that needs a specialist nobody has. The owner's acceptance rests on the builder's measurements for what neither can judge: whether the shapes are anatomically right. The record says so plainly, "not checkable by this team". The framework's "human checks need human evidence" has no word for this case; the builder's notes 36 and 37.
2. A briefing with two addressees. The builder wrote one briefing for the human's decision and for the owner session's; its note 31. With a delegate, a briefing has more than one reader.
3. The builder's notes 23 to 39, one line each: closeout before merge held (23); a live check does not belong among the acceptance criteria (24); which merge method keeps the record true (25); the size limit against "do not condense the finished record" (26); the documents change after a release collides with a next goal that starts at once (27); a kept item that reaches the builder through the owner (28); dates and time zones (29); one status for a goal that is half built and half waiting (30); the second plan was quick (32); context forces out its own template fields (33); where a long list of downloads belongs (34); from Blocked back to work without ceremony (35); a review costs a wait, twice (38); a word to merge that arrived between two reports (39).
4. The size limit of context is the most frequent friction in the builder's notes: 5, 20, 26, 33 and 34. Context stands at 5,992 of 6,000 bytes for the second time.
5. The project's field notes are 26,524 bytes after two goals. They are outside the routine base, but a fresh session that continues them has to read some of them. Watch what the next session reads.

## The project's second release, and the end of the first session, 2026-12-01

Observed in the project at main `57fd4de`, tag `live-2026-12-01.2`, and on the public site.

- The order held again: closeout `0f5d176`, merge `57fd4de`, release from the main version, receipt on the merged commit, in about three minutes. The second release of the day took the name `live-2026-12-01.2`, as the release playbook says.
- The receipt names the rollback target, `live-2026-12-01` at `1b93d13`, each check with its result, that the licence files of every source are served, and what was not checked.
- `git log live-2026-12-01.2..origin/main` is empty: nothing that was accepted waits for a release.
- This session opened the public address: the new place "Lungs" and all three credits are there.
- A second documents-only pull request followed, and this session gave the word to merge it.
- The first builder session ended its work on request. It left a handover in the reset record: what to read first, what a new session cannot see in the code, proposals for the next goal, and what is still unchecked. The record is 3,600 bytes. It points to the open documents pull request without stating its status: "one may be open", with the command that asks the host.

Findings:

1. The routine base with no workstream open is now 15,830 bytes: `AGENTS.md` 6,238, the record 3,600, context 5,992.
2. The reset record became a handover note. The close playbook asks only for the last outcome, the accepted candidate and the archive link. The builder added a section "For the session that takes the next goal". It is useful, and the framework has no place for it; context is full, and `docs/dev/` is the product's.
3. The tool does not let this session start a project session on a turn that the human did not start. A fresh session for the next goal needs one message from the human here. For an owner that is an agent, starting a session is not a free action.
4. The project's field notes are 29,623 bytes, and the handover tells the next session to go on with them.

## The human looked at the result, 2026-12-01

The human opened the released version 0.2.0, looked at the face and wrote: "face does seem to lack muscles and nerves, am i right?" They also judged that it is too early for movement.

What this session then found:

- The model's index has no muscle of facial expression and none of chewing, and of the nerves of the face only the ophthalmic nerve. BodyParts3D 4.0 has none of these. The Z-Anatomy download that the builder already holds has them.
- A rough comparison of names between Z-Anatomy's 7,184 objects and the model's 1,893 parts points to more: ligaments and joints (301 names in Z-Anatomy, 6 matched), lymphoid organs (150, 2 matched), and many muscular names without a match. The two sources name things differently, so these counts overstate the gap. They are a reason for a proper audit, not its result.

Findings:

1. The owner's acceptance was wrong. This session accepted a goal called "Complete body" on five criteria that came from the builder's own list of gaps: lungs, nerves outside the head, the spinal cord, the ear. Nobody had compared the model with a reference that says what a complete body contains. The evidence page says that expected results come from requirements and not from the implementation's own values. Here the requirement itself was derived from the implementation's inventory, and the rule did not catch it.
   - What it suggests: when an outcome claims completeness, or correctness against the world, the plan names the outside reference that defines it, and acceptance includes a sample that the accepting side chooses.
2. One look by the human found what two reviews by sub-agents and two trials by the owner session had missed. Each of those checked what the builder said it had built. The human looked at what they cared about. A delegate that accepts for the human does not replace the human's own look. The release briefing with its link is what invited that look.
3. The limit "nobody with anatomical training has looked" was recorded honestly twice. It was read as a limit of quality, not as a hint that whole groups of parts could be absent.
4. Sessions. The human asked why a new session is wanted, and expects compaction and the records to carry the work. Decision: the first builder session continues. The fresh-session test waits. What will be observed now is how the builder behaves after its context is compacted.

Decisions of this session as the owner: movement is postponed. The next goal is a second pass at the complete body: an audit against Z-Anatomy's inventory and a standard list, an import of everything missing that Z-Anatomy has, hand-made parts where no source has them, and first of all a corrected public statement of what is missing.

## After the correction, 2026-12-01

Observed in the project at commit `0224ed0` on the branch `docs/readme-missing-parts`, draft pull request 5, and in this session itself.

- The builder answered the owner's message within the same turn with a documents-only change. Its new list names eight groups of missing parts; the list it replaces named three.
- This session checked the new list against the model's index: no part is named after a muscle of the face or of chewing, the facial or the trigeminal nerve, the thyroid, parathyroid or parotid gland, a tonsil, a nail, the pericardium, the pleura, a meniscus or anything lymphatic. Of the coverings of the brain there is one fold, the tentorium.
- It also checked the import: every one of the 2,234 meshes of BodyParts3D 4.0 belongs to a part of the model. The gaps are the source's own, not parts that the import dropped.

Findings:

1. A list of what is missing is a claim, and nobody had checked it. The README's "Not in the model" named three groups. It was written from what the builder had decided not to build, not from a comparison. Asked with doubt, the builder found eight groups within minutes, from the index alone. The evidence rules ask what was verified. A statement of absence reads as modesty and escapes that question.
   - What it suggests: a statement of what a result lacks needs its own check, or the label "known gaps, not a complete list".
2. This session's own compaction. Its context was compacted in the middle of this turn: the notes were written and the record and the briefing were edited, with nothing saved to Git yet. What carried the work: the tool's summary, the record, and the inspection of the working tree, which showed three changed files and so the step to resume at. The field notes were too large to be shown again; this session re-read them, 22 KB. One stale sentence had survived in the record: a long project session "is replaced by a fresh one". Comparing the record with the human's last message caught it.
   - What it suggests: the lost-context rule holds when the working tree is inspected first, and "record first, then reply" is what makes that possible. A record that is edited but not saved is thin protection: it lives in one folder on one machine.
3. A reply that owes an answer and a briefing. The human's message held a question, "why do you want a new session?", and an observation that changed the plan. The checkpoint page says that the message matches the saved briefing apart from the status line, and that ordinary answers do not replace a briefing. It does not say where the answer goes when one reply owes both. This session saved the answer as a second paragraph of the briefing.
   - What it suggests: one sentence that says whether an answer to the human's question is saved with the briefing or only accompanies it.

## Second pass: the owner reviews before the handover, 2026-12-01

Observed in the project on the branch `dev/feat-complete-body-second-pass` at `c92cc3a`, draft pull request 6, in the builder's transcript and in the app run from a clean copy.

What the builder did after the change of plan:

- It merged the corrected list of gaps on this session's word given in advance, and planned the second pass with two outside references: the whole inventory of Z-Anatomy and Terminologia Anatomica as Z-Anatomy ships it, 7,191 terms.
- It built an audit tool that writes its documents, took 1,332 parts from Z-Anatomy and drew five by hand. The model grew from 1,893 to 3,017 parts.
- Its turn ended after 132 steps with "not a handover yet": it waits for a review by a sub-agent.

What this session did as the owner, before any handover:

- It wrote its own sample, 641 structures in eleven regions, before it read the builder's walk through the regions: [acceptance sample](/docs/upstream/workstreams/active/chore-field-test-0-9/acceptance-sample.md). 573 are in the model. Of the 68 that are not, the audit names 33 and is silent on 35.
- It read all 209 pairs that the audit had matched by shape and not by name. About a dozen join two different structures, for example the internal and the external oblique muscle, or an artery outside the skull and one inside. The audit counted those as present.
- It looked at the face, the knee and the trunk in the app. The face has its muscles and its nerves.
- It sent the builder six points while the builder waited for its reviewer.

Findings:

1. An outside reference is needed and is not enough. The builder named two, and then wrote the rules that read them. The false "present" came from those rules; the builder's own note 51 says that a yardstick read through the builder's rules is partly the builder's list again. What caught them was a sample that the accepting side wrote for itself, and a full read of the one class of decisions that rested on a rule of thumb.
   - What it suggests, for a goal that claims a whole: the plan names the outside reference; evidence that a rule produces prints each risky decision with its reason, as this audit did, which made 209 pairs readable in minutes; the accepting side brings a sample of its own, written before it sees the builder's evidence.
2. The owner's sample was wrong too, in the other direction. It took a missing name for a missing structure. The patellar ligament is inside the mesh of the thigh muscles, the branches of the facial nerve are one part, the caecum is inside the ascending colon. Only the boxes and then the picture showed it, minutes before the message went out. The builder's note 50 has the same lesson from its side: every check passed while the nails lay under the skin.
   - What it suggests: the evidence page could name looking at the thing as a basis of its own, apart from counting and testing, for anything that is made to be seen.
3. The record stood still while the work moved. At `c92cc3a` the project's record says "State revision: plan-1" and "Next action: package 1", with five packages committed. The builder's context was compacted in the middle of the build. It went on from the tool's summary and opened the record 24 tool calls later; its note 48. The lost-context rule sends a session to a record that no rule keeps current between review points.
   - What it suggests: the builder's proposal. When a package is committed, the same commit ticks it in the record and rewrites the next action.
4. A review before the review point. The builder's turn ended without a handover, and the tool woke this session all the same. The owner used the wait, so its findings and the reviewer's reach the builder together and one round of handover and return is saved. The framework has no place for this and does not forbid it. For a human owner the same moment is a status note they need not read.
5. A restart between two messages worked: the builder's note 47. It repeated the start steps in one command, and the handover section it had written for a stranger served its own author.
6. Reading after the change of plan: the builder read the checkpoint playbook anew and the record once. The rest came from its summary. The routine base at `c92cc3a` is 17,500 bytes: `AGENTS.md` 6,238, record 5,270, context 5,992. The project's field notes are 38,032 bytes.
7. The delegate cost the human nothing this time. The change of plan touched no kept item, and the builder took the owner session's product decisions as the recorded roles say.

The builder's notes 45 to 52, one line each: acceptance against the builder's own list of gaps, which it calls the most important note of this field test (45); a released statement that was wrong, for which the framework has no word (46); a restarted session (47); the start steps after a compaction and a record that stood still (48); evidence whose measuring tool later proved faulty (49); tests passed and the nails were under the skin (50); acceptance by a document that the builder's tool writes (51); a revision hash inside a generated document is content and not host status, context at 5,992 bytes, and two task lists for the same work (52).

## Second pass: the handover and the owner's check, 2026-12-01

Observed in the project at `ce4f33a`, draft pull request 6, and in the app run from a clean copy of that commit.

- The handover answered each of the owner's six points and said where it did not follow them, with the reason. It also reported what the builder's own reviewer had found: sets that held the wrong parts, boxes that were wrong for a third of the objects, 26 structures in no list.
- The owner's check, with one version of its lookup for both commits: 575 of 641 sample structures at `c92cc3a`, 590 at `ce4f33a`. Of the 51 still missing, the audit names 43. The structures behind every pair that the owner had questioned are parts now. All twelve cranial nerves are parts. Eleven regions were walked in the app, and the search found parts under other names.
- The human said, in this session: one long session without new sessions is a goal of the framework, and the test of a fresh session waits.

Findings:

1. Three checks found three different kinds of defect. The builder's reviewer, a fresh agent with the code, found wrong sets and wrong boxes. The owner, with its own list and the audit's printed decisions, found wrong pairs and names that nobody could search. The human, with one look, had found the missing face. None of the three would have found what the others did.
2. A stricter yardstick made the result look worse while it got better. The published count of missing structures rose from 785 to 1,407, because named branches of nerves and vessels now count. The handover says so in one sentence. A reader who compares the two numbers without it sees a loss.
   - What it suggests: when the measure changes, the report gives the old result by the new measure, or says that the two cannot be compared.
3. The accepting side's tool is unverified work too. The owner's lookup was repaired three times in one day: sides inside a name, sets, then hyphens and other names. Each repair moved the count. Two of its counts in the entry above this one came from different versions and could not be compared; the comparison had to be run again.
4. Declining with a reason worked. The owner had written that a reason in the handover may stand in for doing a point. The builder used that for 41 structures. For about a dozen the reason is only that no source has the part, which explains why it was not taken and not why it was not drawn. The owner accepted it for this pass and named it as a subject for the next goal.
5. A question for the human came up inside a technical report. The standard list of anatomy is published under a licence that forbids changed versions, and the audit prints about 1,400 of its names. The builder wrote that this is the owner session's to decide, "or the human's". No rule tells a delegate which of the two. This session passed it on, because it is a question of law about a repository in the human's name.
6. The host cancelled a check again, the third time in this project. The builder's record says "Pending" and the host says "cancelled". Neither word tells the reader that nothing failed and nothing was verified.
7. The human looks before the delegate accepts. This session promised that after its early acceptance had failed. The framework has no form for it: the briefing below asks for a look, which is not an acceptance, and for two decisions, which are not about this result.
8. Long sessions. This session has been compacted more than once and resumed each time from the tool's summary, the record, the notes and the working tree. The builder's session was compacted once and restarted once. Nothing was lost that the records did not hold. What did go stale was text inside the records: one sentence here, the whole plan section there.

## A record that may not move the result, 2026-12-01

Observed in the project's working copy at `ce4f33a`: after the owner's message the builder wrote the owner's decisions and notes into its record and did not commit them, "so that ce4f33a stays the commit you accept". It also started the cancelled macOS check again; the host has it queued.

- Finding: the record lives on the same branch as the result. A record line that arrives between handover and acceptance either moves the commit that is being accepted, and with it every check that names that commit, or it stays unsaved in one folder on one machine. The builder chose the second. The publish playbook separates the result from the commit of its record at the handover, and says nothing about a record change during the wait for acceptance.
  - What it suggests: say that documents-only commits after the handover do not change the accepted result, and that acceptance names the result's commit and not the tip of the branch. The project did exactly that at its first handover: result `70d200a`, record `0f7088a`.

## The human's look, two decisions and the next goal, 2026-12-01

The human looked at the second pass in this session's preview of `ce4f33a` and answered in one message: "it looks excellent!", then "decision a: yes, go with the movement", "decision b: keep the list as it is", "green to proceed further from my side", three requirements for movement and one wish for the roadmap. The words are in the decisions file.

What this session did: it accepted `ce4f33a` as the owner, gave the words to merge and to release version 0.3.0 as three separate statements, passed the human's message on in full, and set the next goal with the plan as a review point. Before the builder planned, it wrote its own [sample of movements](/docs/upstream/workstreams/active/chore-field-test-0-9/acceptance-sample-movement.md).

Findings:

1. The briefing's form carried the answer. Two decisions, marked as separate, each with numbered alternatives and a recommendation, came back as "decision a" and "decision b" in the human's own words. Nothing had to be asked twice. The tool showed the question without a button.
2. The look before acceptance cost the human one message. It gave the delegate's acceptance what its own checks could not: the judgement of the person the product is for. The review path was a preview that the agent ran on the human's machine; the human needed no command.
3. One message of the human held five kinds of content: a judgement of the result, two decisions, requirements for the next goal and a wish for later. Each has a different home: the acceptance record, the decisions, the next plan, the roadmap. The delegate sorted them, and the builder got the message whole. A human who writes to the builder directly would leave that sorting to the builder.
4. A word of the human needed the first request to be read. "Disabled muscles" means the muscles that relax; the first request says "what muscles get tension and what muscle relaxes". Requirements that live in the chat are lost to a session that was not there. The project's context holds the purpose in a few lines and not the requests.
   - What it suggests: when a goal is planned, the plan quotes the human's requirements for it, with their dates, so that later readers do not need the conversation.
5. The gaps of the model became an accepted, postponed problem by the human's word: "it is enough to keep those small missing pieces noted and their lack communicated". The debt list is the framework's home for exactly that.
6. The plan as a review point under direct execution. The agreement lets the builder plan and build without a stop. For this goal the owner asked to see the plan first, because the last goal failed at its criteria and not at its build. The framework allows a stricter choice for one goal; it does not suggest when to make it.
7. The owner's sample came before the builder's plan this time. The first sample was written after the builder's audit existed and before the owner read one of its documents. This one precedes any evidence.

## Movement: the plan as a review point, 2026-12-02

Observed in the project at main `ebe5f59` and on the branch `dev/feat-movement-mode` at `af315ba`, draft pull request 7.

- The order held a third time: closeout `0be26ff`, the three checks on it, merge as `ebe5f59`. The release of version 0.3.0 waits for the check on the merged commit, which the host has queued.
- The builder planned movement and stopped: status "Awaiting plan approval", gate "The owner session's word on the plan". It is the first use of that status in this project.
- The plan carries the human's requirement in the human's words with its date, names an outside reference and says which one it does not use and why, gives each assumption an early test, asks for an early look by the owner, and turns the human's first wish, that an agent can extend the app from its documents, into a criterion: a sub-agent with no other context adds a movement.
- This session approved the plan in one turn, with five additions.

Findings:

1. A quotation that was born from a paraphrase. The plan put "see which muscles work and which are stretched" in quotation marks as the human's first request. The human wrote "see what muscles get tension and what muscle relaxes". The path: this session's kickoff put the request into its own words; the builder wrote them into context as "the owner's description"; the plan, after a compaction, quoted the description as the human. The meaning survived, the words did not, and each step was honest.
   - What it suggests: a quotation of the human names where it can be checked, the session and the date, and is copied from there and not from another document. A relayed request says which sentences are the human's and which are the relay's.
2. A reviewer's memory is not evidence either. This session remembered the open textbook that the plan rejects as free for any use, and was about to say so. The publisher's page says non-commercial; the builder was right. The rule that another agent's report is not one's own check has a twin: one's own recollection is not a check.
3. The plan as a review point paid before anything was built. The questions that the last goal met at its end, what the yardstick is and who reads it, were settled here in an hour between two sessions, without the human.
4. The briefing for a plan had the same form as one for a result: one paragraph, three questions marked as the owner's, one recommendation against. The form carried a plan as well.
5. The host's queue has now held a check four times in this project, twice at a release. The release order makes a release wait for a run that nobody in the project can speed up. The framework is silent on how long to wait and on what to do meanwhile; the builder went on with the next goal, which was right.

## The third release and an early look at movement, 2026-12-02

Observed in the project: receipt `live-2026-12-02` on `ebe5f59`, the public site, and the first slice of movement at `dc31680` on the branch of draft pull request 7, run from a clean copy.

- The release followed the order again. The host cancelled the macOS check on the merged commit; the builder ran it again and did not release on the cancelled run. This session asked the public site what it serves: the released model, 3,021 parts.
- The receipt has a line "Known after the release": one sentence of the About text is untrue and is corrected on the next branch.
- The first slice has a switch, four sliders, and a display with the three kinds of parts and a fourth, "1918 and today differ". For elbow and knee, every muscle of this session's sample is shown in the role that the sample expects.

Findings:

1. A note that did not come. The turn in which the builder released version 0.3.0 and built the first slice ended without a note reaching this session. A message of this session was waiting in the builder's queue and started its next turn at once, and the only note described that turn: the correction of one sentence. This session learned of a release from Git and the host. The rule "inspect the repository; it wins over prose" is what found it.
   - What it suggests, for anyone who follows another session: the absence of a note is not the absence of an event. Inspect at every wake-up, whatever the note says.
2. A released statement that is wrong now has a place. The builder's note 46 had no word for it. Its third receipt carries "Known after the release", with what is untrue and where the correction is. The release playbook's list for a receipt could take that line.
3. The early look found three things that no test of the plan would have found: parts with geometry on both sides of the body, which belong to no limb and stay in the air when a limb moves; a length "longer" beside a muscle that "works"; ligaments marked tight by the direction of a movement and not by its end. The builder's test said that a joint marks parts of its own side only. Parts without a side fell through it.
   - The order of the check was: look, then count. A faint line in the picture led to a query over the data, which named 17 parts.
4. The sample confirmed more than it corrected this time. Its one difference from the textbook of 1918 was already marked by the builder as a difference between 1918 and today, which was one of the owner's additions to the plan.
5. A quality that nobody had written down. The display follows the direction of the movement: bending marks the benders, moving back marks the straighteners. The plan does not say so and the owner had not asked for it. It is what the human's sentence "see how muscles work" needs, and it was found by using the thing.
6. The reviewer's window. The browser pane was narrow, the app showed its narrow layout, and the first screenshot was of a legend that covered the body. A check of a page depends on the size of the window that checks it; this one was set to a desktop size on purpose after that.

## A usage limit in the middle of a goal, 2026-12-02

Observed in the project at `2301a82` on the branch of draft pull request 7, and in this session.

- The builder's turn was cut by the usage limit of the human's plan, late on 2026-12-01. Before the cut it had saved and uploaded the three fixes from the owner's early look and its notes on the textbook's passages for the other joints. The three checks passed on that commit.
- Its record names the next step exactly: which joints, in which order, and where the notes are. The record is 6,119 bytes, 119 over its limit, and the builder said so in its last message. The gate line still names a look that is done, and the saved briefing is the one before the pause.
- This session was stopped by the same limit while it answered the builder's note. The human wrote two words, "Try again". This session repeated the session-start steps and found both repositories as the records describe them. It asked the data whether the first fix holds: no part is left outside its limb. Then it told the builder to continue.

Findings:

1. The work survived a stop of both sessions at once, because nothing of value was unsaved: small commits, uploaded, and a next action in the record. The rule for a session that ends before its review point did what it is for.
2. The size limit and a forced stop pull against each other. At the moment when a complete state matters most, there is no time to move old lines out of the record. The builder chose a complete record over a short one and declared the excess. In a project nothing enforces the limit, so nothing failed.
   - What it suggests: say that a save under a forced stop may exceed the limit, that it says so in the record, and that the next session brings it back under.
3. The report of the pause lived in the conversation only. The briefing file was not replaced, so the repository tells a reader that the builder waits for a look. The tool passed on 400 of the report's 2,393 characters. The checkpoint playbook has a label for a briefing that could not be saved; the cut left no time for it.
4. One limit, three roles. The human's plan pays for both sessions, so a limit stops the builder and its owner together, and only the human can start them again. A delegate cannot report a stop that stops the delegate. The human learned of it from the tool, not from a briefing.
5. For the long-session goal: this session and the builder's have now come through compaction, a restart and a forced stop. Each time the records and the repository carried the work, and what went stale was text inside a record.

## Movement: all joints built, and a second early look, 2026-12-02

Observed in the project at `77b5d84` on the branch of draft pull request 7, and in the app run from a clean copy.

- After the forced stop the builder repeated its start steps and repaired its record before anything else: back under the limit, with the evidence moved to a verification file. Then it built the six other joints, dragging a limb in the view, the pose in the page's address, and the documents. The three checks pass on that commit.
- Its turn ended "not a handover yet": two sub-agents were at work, one reviewing a fixed commit, one adding a movement from the document alone.
- This session used the wait, as in the last goal. It read the eight tables against its own sample of movements, loaded twelve poses through the address, and dragged a forearm.

What it found:

- Of the 24 movements that sample and tables share, 19 agree muscle for muscle and ligament for ligament.
- Four differences, all of one kind: today's teaching names a muscle or a ligament that the book of 1918 does not, or names less. The builder's own comparison had caught the opposite kind only.
- One fault that anyone sees: when the arm moves, a nerve of the thigh and a strip of the thigh's skin are swept along with it. The resting hand hangs beside the thigh, and the rule "a point belongs to the nearest bone" gives the hand what belongs to the leg.

Findings:

1. Each fix answered the last fault exactly, and the next fault was its mirror. The first slice left parts behind; the test then said that no part is left behind; now too much is taken along. A test written from a fault checks that fault. What found both was a look at an unusual pose with every layer on.
2. A comparison with a reference has a direction. "Where the old book and today's teaching differ" was read as: what the old book says and today's does not. The other half, what today's teaching says and the old book does not, needs a list made from today's side. The owner's sample was such a list.
   - What it suggests: when a reference is old or partial by choice, the plan says so and names who covers the other side.
3. A feature for users served the reviewer. The pose lives in the page's address, so twelve poses were twelve addresses and took minutes. The first early look had needed clicks and a search to reach one pose. A result that can be reached by an address can be reviewed, repeated and quoted.
4. A record repaired first. The note of the forced stop had suggested that the next session brings an oversized record back under its limit. The builder did it unasked, as its first commit after resuming.
5. The wait for the builder's reviewers is becoming the owner's review slot. Twice now the owner's findings and the reviewers' reach the builder in the same round. Nobody planned it; the tool wakes the owner whenever the builder's turn ends, also when the turn ends in waiting.

## Movement: the handover and the owner's check, 2026-12-02

Observed in the project at `a01875b` on the branch of draft pull request 7, and in the app run from a clean copy.

- The handover answers each finding of the owner's second early look and says where it did not follow one. It links a file with both sub-agents' reports, and in it every finding has a verdict: fixed, answered and not changed, open on the roadmap, open and small, or found right.
- The reviewer, a fresh agent with the code and no browser, found what neither the builder nor the owner had: opening the mouth moved a band of the colon, the same slider values gave different poses, the two knees turned around lines 8 degrees apart.
- The second sub-agent had the document for adding a movement and nothing else. It added the wrist's sideways movements, which are in the product now, and named seven places where the document was unclear.
- The owner's check took one turn: its own run of the tests, twelve poses through the address, the tables against the sample, the review file. Nothing blocks. The acceptance waits for the human's look.

Findings:

1. The owner's rule was applied against the owner. The sample says that the builder's reference decides, and that where it is silent a difference stays open. On one muscle the comparison book is silent, the reviewer agreed with the owner, and the builder still added nothing "from memory". It asked for a second book. Two agents that remember the same thing are not a source; the builder said so in those words.
2. A verdict for each finding is a form worth keeping. "Another agent's report is not your own check" tells an agent what a report is not. The review file shows what to do with one: say for each finding whether you confirmed it, changed something, or left it and why.
3. The criterion that came from the human's first wish worked as a test. "An agent adds a movement from the document alone" produced a feature and a better document. It is the only criterion of this goal that an outsider carried out.
4. The builder asked the owner a question in the form of a checkpoint: two alternatives, consequences, a recommendation. Between two sessions the form worked as it does toward the human.
5. What is poor is said three times: in the handover, in the app's help, in the roadmap's next part. The human reads it before looking. After the release that was accepted too early, each handover has named its limits more exactly than the one before.
6. The owner asks the human for a look and for one decision, the order of the next goals. The builder had proposed an order and marked it as its own proposal in the roadmap; the owner recommends another. The roadmap's line "the owner session confirms it with the human" kept the choice where it belongs.

## A second forced stop, at a review point, 2026-12-02

Observed in the project at `481ed6c` and in this session.

- The usage limit cut the builder again, in a small task: five rows to change after reading a second textbook. It had read the book and saved its notes. Its record's next action says what is read and what is not yet changed, as the owner had asked after the first stop. No row, test or count changed. The record stayed within its limit this time.
- This session was stopped as well. Its preview, which the human needs for the look that the gate waits for, was gone with it. The human wrote "Try again"; this session restarted the builder and the preview.

Findings:

1. A lesson from the first stop was applied in the second. The owner had asked for the half-done step to be named in the record's next action, and the builder did it. The state after the second stop needed no reading of the conversation.
2. A review path can stop with the session that offers it. "A preview that the agent runs" exists only while the agent's session runs. A human who comes to look after a stop finds nothing at the address. The framework names the review path in context; it does not say that the path must outlive the session or how the human starts it alone.
   - What it suggests: where the human's look matters, the briefing also gives a way to see the result that needs no running agent, such as two commands or a released test version.
3. The limit is a cost that the plan did not count. Both sessions draw on one allowance. The owner's own checks, many pictures of the model among them, used a large share of it. A check that reads data costs little and a check that looks costs much, and the look found the faults. That trade is real and nothing in the framework speaks of what a check costs.
4. Two words from the human restarted the work twice. "Try again" names no action. It was read as: resume what the stop interrupted, and nothing more. The open look and the open decision stay open.

## Six rows after a second book, 2026-12-02

Observed in the project at `6fcf353`: the builder read a second textbook of today to compare, and marked six more rows as differing from the book of 1918. Twenty rows are marked so now. The one muscle on which the owner's sample and the first comparison book had disagreed is settled: the second book says what the sample says. This session read the difference against the handed-over commit, which touches rows, their tests and two sentences that count them, and ran the tests on its copy: 146 pass.

Findings:

1. A second reference settled what two agents' memories could not. Nobody was asked to believe anybody. The cost was one small turn and one forced stop.
2. The result under review moved after the handover, by the owner's own word. The acceptance will name the later commit. What was tried in the app was the earlier one, and the record says which check belongs to which commit.
3. The builder's notes say how the book was read: the publisher's site and its host refuse automated readers, so the texts came through a public interface of another archive that offers them to programs. The notes name the interface, and nothing of the text is stored. The framework has no rule on how an agent may read a source for research; the builder wrote down what it did, which let the owner judge it.

## The human's try of movement, and a decision handed back, 2026-12-02

The human tried the Move mode in this session's preview and wrote: "proceed with whatever order you prefer. i can move arms, legs and jaw in move mode." This session accepted the result at project commit `6fcf353`, gave the words to merge and to release version 0.4.0, set the order it had recommended, and named the second part of movement as the next goal, with the plan as a review point again.

Findings:

1. The human handed a decision back. The briefing had offered three orders with a recommendation; the answer was "whatever order you prefer". Because the recommendation and its reason were written down before the answer, "whatever you prefer" has a content that can be checked later. Without a recorded recommendation it would have been a blank cheque.
   - What it suggests: a line in the checkpoint playbook. When the human leaves a choice to the agent, the agent records which option it takes and that the human left it open, in the human's words.
2. The human's report of a look was one plain sentence about what worked. It is neither praise nor an acceptance, and it was enough for a delegate to accept on, together with its own checks. The framework's rule that vague praise is no approval did not apply, because nothing was asked of the human except to look.
3. The human's look came after two forced stops and two restarts by the human. From their side the last day was: one decision on a plan they never saw, two "Try again", one look. The owner session carried the rest. That is the cooperation the long-session goal describes, and its price was the allowance.
4. A goal's limits travelled into the next goal without loss. What the builder's review had left open is the scope of the second part, in the roadmap, in the briefing to the human and in the owner's order of weight.

## An outage of the host, and a second plan review, 2026-12-02

Observed in the project: movement closed at `dbb45f3` on the branch of draft pull request 7; a new branch for the second part of movement at `6abe7fb`, with a plan and the status "Awaiting plan approval".

- The host's checks did not run. This session asked the host's status page: a major outage of its Actions. The builder merged nothing and released nothing. It started the next goal's branch from the closed, unmerged commit, wrote that down as its own reversible decision, and left the draft pull request for the day the main version holds movement.
- The plan for the second part came in the same form as the first, with one question for the owner: whether typical ranges may come from a federal regulation, read online. This session approved the plan and chose the regulation.

Findings:

1. An accepted result can wait on a third party. Accept, close, merge, release is the framework's order, and the step from close to merge needs the host's checks. With the host down, the human has an acceptance and no release. The builder waited, which is right. The framework names no other evidence for that case and no one who may decide to go without the host.
   - What it suggests: say that the order waits when the host cannot check, that work on the next goal may go on from the closed commit, and that merging on other evidence is a decision of the human.
2. The plan carried lessons that nobody asked it to carry. After two forced stops: "a slice is built so that a cut leaves the last upload whole". After the owner's sample: it "is read against the tables at the handover, not before". The builder protects the independence of the yardstick that will be held against it.
3. A third kind of promise. The plan says what it will do well, what it leaves, and between them what will be "better than now, and still a drawing". Criteria that only pass or fail have no place for that middle. It was the most useful paragraph for the decision to approve.
4. The owner asked for its early look to be made cheap: two addresses with the pose in them. The cost of a check has become part of how checks are ordered.

## The host returns, a third forced stop, and a cheap early look, 2026-12-03

Observed in the project: draft pull request 7 with all three checks passed on `dbb45f3`; the second part of movement at `fe9ed1c`, slice 1 of six.

- The host's checks came back. The accepted first part of movement had waited about a day for them, with the builder at work on the second part. This session asked the host itself and told the builder to merge and release first, before the next slice.
- The usage limit stopped both sessions a third time. The human reset it and wrote: "please proceed (tell builder to continue)".
- The early look at slice 1 took three addresses from the builder and three small pictures: the muscles between trunk and limbs no longer tear. No change was asked for.

Findings:

1. An accepted result can fall behind new work. While the host was down, the builder rightly went on. When the host returned, nothing in the framework said which comes first, the waiting release or the running slice. The owner decided: the release. A rule would be short: what is accepted and can be released is released before new work continues.
2. The human has learned the restart. The first time they wrote "Try again"; the third time they named the relay: tell the builder to continue. The human now carries a step of the procedure in their head that no document describes: after a stop, the owner session must be told, and it tells the builder.
   - What it suggests: for work with more than one session, the start page or the context names who restarts whom after a stop.
3. The builder's report on the slice has a section that no rule asks for: what did not come out as planned. A count that was meant to fall barely fell; a first attempt was dropped. The evidence rules know Passed, Failed, Skipped and Pending for checks. They have no line for an assumption that was tested and did not hold, and that line was the most useful part of the report.
4. The early look cost three pictures, because the builder had been asked for addresses. The first early look of the goal before had cost about thirty steps.

## The fourth release, 2026-12-03

Observed in the project: receipt `live-2026-12-03` on `b918e6d`, the merge of pull request 7; the public site; draft pull requests 8 and 9.

- The release followed the order: closeout, the three checks on the closed commit, merge, the checks on the merged commit, release, receipt, then a documents-only change. This session asked the public site: the released model, and the joints of the Move mode, 15 of them.
- The receipt has a line "Known to be poor in this version", five points, and a line "Not verified by anyone". Both were asked for by the owner at acceptance.
- The builder did what was asked in the order asked: the waiting release first, then the next slice.

Findings:

1. The receipt has grown by use. The release playbook lists environment, version, whose word, who deployed and verified, rollback target, checks and what was not checked. Over four releases this project added: the accepted commit and the closeout beside the released one, what became known after the release, and what is known to be poor. Each addition answered something that had gone wrong or been asked. They are candidates for the playbook's list.
2. Whose word, twice. The receipt says "on the owner session's word of 2026-12-02, repeated on 2026-12-03". A word that waited a day behind an outage was confirmed before it was used. The framework says that approval in one context does not extend to the next; the builder had not been told to ask again, and the owner had repeated the word unasked. Both sides treated a stale word as needing a fresh one.
3. A look that the owner did not take. Slice 2 was reported and not looked at, by decision: the handover is the place for the check, and the allowance is short. The record says which slice was looked at and which was not.

## A note that waited for the human, and a handover in two parts, 2026-12-03

Observed in the project at `997d7ad` on the branch of draft pull request 9: slice 3 of six, the trunk and the neck, with the builder's offer to hand over slices 1 to 3 as a first part. Its three checks passed on that commit. The documents change after the release is merged.

- The builder's note reached this session only together with a message of the human: "have you not receive the message from builder again?" The tool had stopped waking this session after several of the builder's turns in a row, and held the note for the human's next message.
- This session took the offer: a first part now. It asked the builder to do review, fixes and handover in one turn, and to start the next slice on a branch of its own afterwards.

Findings:

1. A precaution of the owner made the human the clock. After the forced stops, this session had asked the builder for one slice a turn. Each end of a turn has to wake the owner; the tool wakes it only so many times in a row without the human; then the human has to ask whether the message came. The saving of each slice was what protected the work, not the short turns. The order was withdrawn.
   - What it suggests for work with more than one session: save often and end turns seldom. A turn ends for a decision, a handover or a real limit, as the framework says of sessions; the same holds between sessions.
2. A criterion without a value. The plan asked that the time for a step of the trunk be measured, and set no value at which it fails. The builder measured, said that the plan gives it nothing to judge by, and handed the judgement to the owner. A measurement without a limit is evidence that somebody has to turn into a decision later; better at the plan.
3. The offer of a handover in two parts was the builder's, on a word the owner had given in advance and with a condition: clearly better than the last version, and standing on its own. The builder argued the condition and gave both alternatives with their cost. A goal changed its shape in the middle without the human, inside limits that were set before.
4. Honest rows. One row is left out because no text of today could be read for it, although the owner's sample has it from memory. The rule that neither side wins from memory held a second time.

## The first half of the second movement goal: handover and check, 2026-12-03

Observed in the project at `05b06cb` on the branch of draft pull request 9; the result is `8c78c87`. The second half has begun on a branch of its own.

- The builder did review, fixes, the right side and the handover in one turn, as asked, and a cut in the middle of it left a record that said "the handover of the first part is half done". The handover came in the turn after.
- Its independent reviewer found one real fault: after the spine and another joint had moved, "Rest position" left the trunk bent. Fixed, with a test.
- The owner's check: its own run of 188 tests and the smoke test, four poses through addresses, the new tables against its sample. Two rows differ and are sent back to be looked up. The acceptance waits for the human's look.
- While the owner tried the poses, the human was in the same preview and clicked in it. The tool said so.

Findings:

1. The human and the delegate looked at the same thing at the same time. The preview pane is one page for both. The human's click changed the camera under the delegate's check, and the tool reported the click. Nothing was harmed. It shows that the review path is shared ground: the delegate should say when it is trying a result, and should leave the page in a plain state when it asks the human to look.
2. The message that the builder had finished reached the owner three times in a row only with a push from the human. The human now watches the builder's session themself and tells the owner. The delegate was meant to save the human that watching.
   - What it suggests: for work with more than one session, a recorded way for the builder to reach the owner that does not pass through the human, or a plain statement that there is none and the human is the bell.
3. The handover names six things that are "not as it should be, and stay so in this part". The list is longer than the list of what is new. A human reads both before looking. Since the release that was accepted too early, no result of this project has been presented as better than it is.

## The second half: an interim note from the builder, 2026-12-03

- The builder ended a turn with the words "Not a handover yet": slices 4 and 5 are saved as `d992969` on `dev/feat-movement-second-half`, and slice 6 runs in two sub-agents (the trial of the guide with the bent knee, and an independent review). Observed in the project at that time: nine commits after `8c78c87` within two hours; a draft pull request 10 whose base is the branch of the first part; the three runs of the host for `d992969` not finished.
- The app woke this session with "none of the sessions you started is working now", while the state of that session read "working" with no process running: its sub-agents were still out. To the controller, a turn that ends while sub-agents run looks like an idle session. The first line of the note said what it was, and that prevented a wrong reading. For the report: an interim note should say in its first words that it is not a handover; the framework could ask for that.
- The plan file of the goal already says for slices 4 and 5 what did not come out as planned: spreading has no handle, the thumb is not set against the fingers, one pair of 16 limits has a source, the sole is one pin, a fold of skin stays under a raised arm. Not checked by this session: anything of the second half. Its checks come at the handover, as agreed.
- The look of the human at the first half was still open when this note arrived. The usage limit of this session was reached during the inspection, for the fourth time in the project; the inspection stopped after the repository, the pull requests and the state of the session.

## The fourth stop by the usage limit, and the restart, 2026-12-03

- Both sessions were stopped at about 21:40. The app told this session that the builder "ended its turn with an error". The human wrote "Try again" at about 23:30, which by the standing reading resumes the interrupted work and approves nothing.
- Observed before the restart, read only: the second half at `d992969` in the builder's copy and on the host, the copy clean; the three runs of the host for `d992969` passed; the first half unchanged; this session's preview still running.
- The two sub-agents of slice 6 had died with the limit. Their state was in no document: the builder's record names slice 6 and its two sub-agents as the next action, and says nothing of whether they were started, of their task numbers or of their worktrees. One worktree held three untracked test files of the reviewer, the other was empty, and both stood two commits behind the branch. Only the builder's own transcript and the folders on this machine showed that. A fresh session would have started both again and left the folders behind.
- A third worktree of an earlier sub-agent still stands in the builder's copy. For the report: sub-agents leave folders and branches that no record names and no playbook asks to remove; the close playbook could ask for it.
- The restart took one message with the status above. The builder's turn started on it.

## The human's look at the first half: a fault that the owner's window hid, 2026-12-03

- The human, verbatim: "collarborne may be moved up but not down, back but not front. trunk and neck new movements seem to be looking okay."
- This session's tests at `05b06cb`: by the sliders both collarbones go all four ways (the middle of the upper arm bone 2.1 cm down, 5.6 cm up, 5.7 cm back, 5.5 cm forwards); a real drag of the left collarbone in the front view lowers it to its limit and raises it to its limit. Read in the code and not run: a drag turns one pair of movements only, the one whose axis points most towards the viewer, so drawing forwards and back cannot be dragged from the front.
- The cause that fits: the human looks in the app's browser pane, which was 380 px wide. There the panel with the sliders covers the body, lowering is 2 cm, and drawing forwards runs towards the viewer. Not known: how the human moved the bone. Asked.
- The owner's checks of this part ran in an emulated window of 1,280 by 800 px, because the pane is narrow, and the briefing told the human that a wide window is better. So the owner checked a layout that the human does not use, and put a warning where a check belonged. For the report: the acceptance method lacks a line, "try the result in the window and by the means the human will use"; a handover should name the window sizes that were tried.
- The early look did its work a second time. The human found in minutes what 188 tests, an independent review and the owner's four poses had not. All three asked whether the mechanism is right; none asked whether a person gets there.
- Decision of this session as the owner: no separate acceptance or release of the first half. The repair goes onto the second-half branch; one acceptance, one merge and one release for the whole goal. Reason: the second half is close, and every release costs a closeout and three runs of the host out of a tight usage allowance. The briefing of build-23 had promised a release after the look; the human is told that this changed.
- Cost of the check: the pane was hidden while a longer test script ran; a hidden page slows its timers, and the script ran into the tool's limit of 45 seconds. Tests through the app's own object (`ohb.setJointAngle`, `ohb.mover.boundsNow`) were quick and exact, and cheaper than pictures.
- The builder was at work when the finding was sent; the message was queued. Whether it was read is not known at this point.
- The human's answer, 2026-12-03: "Sliders". The cause that fits is therefore the one above: sliders in a window of 380 px. Passed to the builder, again as a queued message: it was at work, had saved the trial with the bent knee as `886bc44` and had unsaved changes in its copy. One click on a reply button gave this answer; the question had been put so that a click could answer it.

## The whole second movement goal: handover, the owner's checks and the missed finish, 2026-12-04

- The builder handed the second half over at `0a3f22d` and, after my two queued messages, the repair of the collarbone at `b8a1fa5` (records `fc616f1`). Its choice for the repair: when a slider is moved by hand and its movement would cross under 10 pixels or run mostly towards the viewer, the view goes to the joint; a button "Show" beside every slider; a drag seen from the side follows the pointer in two movements. It measured the human's finding in pixels: at 380 by 719 the lowered shoulder crossed 2 pixels. It also listed, as asked, which of 32 pairs of movements can be dragged from the front (13), from another side (7) and by slider alone (12).
- This session's checks at `fc616f1` on a clean copy: `npm run check` (231 tests) and `npm run smoke` pass. The tables for fingers, thumb, toes, big toe and sole agree with the sample written beforehand wherever the sample speaks; the knee's turn is not in the sample and agrees with what I know from memory. The two rows sent back at the first half were looked up and left out with their reasons in the tables: the model has the longus colli on the left side only, and the rotators are one part without a side. The first is a gap of the model that belongs on the published list.
- Tried at 380 by 719 with real clicks on the sliders: lowering the left collarbone brings the view close from the front; drawing it forwards or back brings a view from the side; body and sliders are seen together. Poses by address: a fist, a sole turned in with the big toe lifted, a bent knee turned outwards. Not tried: dragging, a wide window, a phone, the right side.
- Seen and not followed up: while my test tab was not in front, the sign "Working" stayed on the page for some seconds after the app's own state said "ready". The page reported itself as hidden, and a hidden page slows its timers, so this may be the test and not the app.
- A fault of the source data that the builder's review found: the files of the left and the right short bender of the thumb lie in each other's place. The build exchanges the two by a named rule, and a test asks of every part named in a table that it lies on its side. Three more pairs are listed as doubtful.
- The missed finish. The human had to tell this session that the builder had finished: "you did not catch the builder finish again. can you do something about it so i dont have to keep an eye on it?" What fits: both of my messages were queued behind the builder's running turn, and the turns they started ended without waking this session. The note about the first handover (`0a3f22d`) never reached this session at all. The same happened on 2026-12-02. A notice at the builder's next idle moment was refused by the app for this kind of session.
- What changes: no message into a working builder's queue unless it must stop something; while the builder has a long task, a timed check of this session's own as a net. Saved in this session's memory, so that it survives compaction. Not yet tried: the timed check.
- For the report: the framework's text on collaboration assumes that a controller hears when the builder stops. It needs a line that the controller keeps a fallback of its own, and that a message into a running turn can cost the wake-up. Otherwise the human becomes the monitor, which is the dearest one there is.
- For the report, second: the builder turned a vague finding ("not down, not front") into a measure (pixels crossed, share across the screen) and tested all 60 movements by it. The owner's requirement had been one sentence; the measure was the builder's. That division worked.

## The human's second look: one behaviour taken out, 2026-12-04

- The human, verbatim: "yes, the view moves by itself is disturbing. the button "show" is more than enough. user can click it whenever they want. but the custom view angle that user set manually should not be reset by that!" And: "i also notices that some moves reveal the ligaments. i guess that's intentional. if so then i think that's a great job!" And: "overall, i really like the job. very well done!" With a picture: the raised left shoulder from near, a white piece circled.
- The white piece is the left costoclavicular ligament from Z-Anatomy, 12 triangles, marked "ligament tight" for raising the shoulder (Gray, p. 315). Intended; told to the human.
- The builder's handover had named the self-moving view under "not as it should be" ("the view moves by itself and there is no switch for it"), and the owner's briefing carried that on as a point to watch ("Say so if it disturbs you"). The human decided it in one sentence. An honest list of doubts at a handover, carried into the briefing, turns a later complaint into a quick decision.
- The owner's reading of "should not be reset by that" (a view set by hand is changed only by the person, "Show" and "Reset view") was told to the human, not asked.
- The owner added one requirement of its own: the "Show" button stands out when a movement cannot be seen in the present view, so that the first finding does not return when the flight is gone. Named to the builder as the owner's addition, to be left out if it is not small.
- Order chosen: the builder changes and hands over; this session tries it at 380 px; then acceptance, merge and release as three words. No third look is asked of the human; they can still ask for one.
- The message went to an idle builder, and its turn started on it. By this session's reading its end will wake this session; a timed check is set as a net all the same.

## Goal 5 accepted; the watch that caught the finish, 2026-12-04

- The watch on the builder's working copy fired at 01:12, seconds after its handover commit `767b945`; the session's state read idle in the same minute. The app's own wake-up had not arrived before the watch; whether it would have come is not known, because the turn that the watch started was already running. The timed check set for 01:29 was not needed and was replaced by one for the release.
- The means, for the report: a small loop in a background task that reads the newest commit of the builder's working copy every 20 seconds and ends when a handover commit appears. It costs no model time while it waits. It rests on the builder's habit of naming its last commit "Handover ...", which is a convention worth writing down.
- The builder's change `74371e2`: the flight on a slider's move is taken out; "Show" stays and gets a blue outline where a movement cannot be seen in the present view (the owner's addition, about forty lines by the builder's count). The builder named a second reading of the human's sentence on its own ("Show" itself should keep the direction set by hand) and built the owner's reading. Two readers, two readings: the question went to the human with two buttons and holds nothing.
- This session's checks at `767b945`: 233 tests and the smoke check pass on a clean copy; the host's three runs passed. At 380 by 719 with real clicks: two slider moves leave the whole-body view untouched; "Show" brings the collarbones near and its outline goes; a view turned by hand stays through two more slider moves; "Reset view" brings the body back.
- Acceptance at `767b945`, with the words to merge and to release as 0.5.0, each on its own, in one message to the idle builder.
- For the report: the builder's "one thing for you to weigh" is a pattern to keep. A builder that builds the ordered reading and names the other one costs nothing and may save a release.
- For the report: three working folders of sub-agents are still in the builder's copy. Removing them is a deletion, which the human keeps; no document says who clears such folders, so they stay.

## The human's answer on "Show"; the merge and a queue at the host, 2026-12-04

- The human answered the open question with one click on the button "Turn to the movement". "Show" stays as built. Two agents had read one sentence in two ways; a question with two plain buttons, which held nothing, closed it at the cost of one click.
- The answer is not sent to the builder yet: no change follows from it, and a message would start a turn while the builder waits on its own watcher. It rides with the next message.
- The builder closed out and merged both pull requests. This session read the host's runs itself: three passed jobs on `a5c2589` before the first merge and on `6dbe12f` before the second. On the merged main the job on a Mac stood in the host's queue; the builder did not release, set a watcher of its own and ended its turn. That is the order "a cancelled or pending run is not a pass" at work.
- The wake-ups this time: the watch's event "main moved" came first, the app's note about the builder's turn end some minutes later. The builder's turn had been started by a message delivered to an idle builder, and its end did wake this session, as this session's reading says.
- For the report: a release that waits on a host's queue leaves both agents idle with watchers. Who wakes whom is nowhere written; here the builder watches the run and the owner watches the receipt, and that division came about by itself.

## Version 0.5.0 released; goal 6 named; the fifth usage stop, 2026-12-04

- The watch fired on the receipt `live-2026-12-04` at 01:45, seconds after the tag. The builder had not released on the cancelled macOS job and had run it again. This session tried the public site at 380 by 719: "About" names 0.5.0; a click on the collarbone's first slider left the view exactly as it was; "Show" brought the joint near and lost its outline.
- One message to the idle builder: the word to merge its documents after the release (pull request 11), the human's answer on "Show", and goal 6 for planning with the owner's requirements (a slider over the stride, no view that moves by itself, named sources, what the model cannot do, slices, the right longus colli).
- The owner's sample for walking and running was written before the builder's plan existed: `acceptance-sample-gait.md`.
- The usage limit was reached in this turn, the fifth stop. The builder had just begun its planning turn and gets no warning. No watch and no timed check is set for it: after the stop, both repositories are to be inspected first.

## The restart after the fifth usage stop, 2026-12-04

- The builder's turn ended with the limit's error some minutes after this session's own stop; the app's note about it reached this session only with the human's next message, about eight hours later: "please nudge the builder. it has stopped because of the usage limit." The human had to see the stop and say so. No watch of this session can run through a usage stop, because the watch spends the same allowance.
- Found at 10:34: the builder's working copy clean at `4123b4e`, its record "No active workstream", pull request 11 open with three passed jobs. Nothing of the message with goal 6 had been carried out. The restart message named that state and said that the earlier message's four points stand, instead of repeating them.
- For the report: a usage stop is the one event at which the human is the only one awake. The framework could give it a line: what each session writes down before a stop it can see coming, and that the first act after it is an inspection, not a continuation. This session got a warning of the limit and wrote the record first; the builder got none.
- For the report, second: the owner asked the builder to push early during planning too, so that a stop loses little. The framework's build page says this of implementation only.

## The plan of goal 6, read and approved, 2026-12-04

- The builder merged its documents after the release, closed the point on "Show", and wrote the plan in five pushed commits within about a quarter of an hour: an outline first, then notes on each source read, then the proposal. The request to push early in planning was followed to the letter. The watch fired on the record's status "Awaiting plan approval" at `d168d2a`; the session's state then read "needs input".
- What makes the plan good: it measured before it promised (a pose of both legs takes 239 ms through today's call, four poses a second, and it says where the time goes); it names what it did not read and why (five hosts refused automated reading and were left alone); it says that the sources were read through fetching sub-agents and that each passage is read again when its row is written; it asks four closed questions, each with its recommendation.
- The owner's reading against the own sample: the angles of hip, knee and ankle agree. Six points differ or are missing, and the builder was told which, without the sample's values, so that its reading is not drawn towards them: iliacus, tibialis posterior and the peroneals, the long flexors of the toes, rectus femoris, the toes at preswing.
- A decision the owner took and told the human instead of asking: rows from two texts that are free to read and not under an open licence, facts and numbers only, each cited. Until now rows came from a public-domain book and open textbooks. The framework's line "ask the human only for material decisions" leaves open whether the legal standing of a source is one; the owner judged it reversible (a row can be taken out) and put it first in the briefing.
- The owner added one wish of its own, a drawn floor with the body lifted so that the lower foot stands on it, marked as the builder's to decline. A wish with the right to decline is a third thing beside a requirement and a decision; the framework has no word for it, and it worked before (the "Show" outline).
- For the report: the plan page asks for scope, criteria and slices. This plan's most useful parts were none of those: a measure taken before the plan, and a list of what was tried and refused. Both could be asked for by the plan page.

## Slice 1 of goal 6: a wish that found a fault, 2026-12-04

- The builder handed slice 1 over at `21aa416`, forty minutes after the approval, in eight pushed commits: the right longus colli, the notes of both sources heading by heading, the data file with the pose in one call, the try in the browser, the tests, the guide for a new animation, the handover. The background wait on its working copy fired within half a minute of the handover commit.
- The owner's wish for a floor, given with the right to decline, was small to build and showed a fault that no number had shown: at the landing the front foot hangs 103 mm above the floor. The builder traced it to the source's way of counting the hip's angle, said that no text it had read supports its reading, tried the reading in the page (no foot further than 34 mm), left the file as the source has it, wrote the fault into the app and the README, and opened its briefing with the fault and four choices. A handover that begins with what is wrong is the best one of this project.
- The owner's look on a clean copy: 255 tests and the smoke check pass. At 380 by 719 with the page in front and real clicks: play and pause; the view the same before and after; 21 poses a second, drawn; a click on the stride's slider; "From the front". The builder could not measure drawn poses, because its browser pane is not on a screen; the owner's pane is, so the measure the plan asked for came from the owner. Not tried: a wide window, the skin, "A quarter", "Leave". An own measure of the feet's height by script failed on a wrong guess about the test hook and was dropped; the picture at 0 per cent shows the fault plainly.
- The links of paused strides in the handover, asked for at the approval, let the owner see what the builder saw with one address.
- The rows against the owner's sample: the five passages asked about were answered from the chapter, heading by heading, and where the two texts differ the row says so. The sample was wrong or coarser in three of the five; it did its work as a list of questions, not as a key.
- Decision on the hip: the builder's choice 1 (look for a text, bounded to half an hour) with choice 2 as its fallback and no further question. The owner gave what it remembers of the author's later book as a place to look, named as memory and not as a source.
- The data set for running: the builder's fetches were refused by the host; the owner's browser read the page as a person would: CC BY 4.0, 770.58 MB, version 5 of 2023-03-02. The question went to the human with licence and size and two buttons, and holds nothing. It was also said that the data set gives no muscles, so that an allowance is not mistaken for running.
- For the report: three times now the owner's own instruments, a pane on a screen and a browser that hosts do not refuse, gave evidence the builder could not get. The framework treats evidence as the builder's to bring; a line could say that the one who accepts may hold instruments the builder lacks, and that a handover names what it could not measure and why.

## Walking repaired; walking to be released alone, 2026-12-04

- Thirteen minutes after the decision on the hip the builder handed over at `2efd9ea`: it had looked for half an hour's worth of texts, found two that give the second set of numbers without saying from where they count, and took the fallback as ordered, without a further question. Each of the six keys names the source's number and the reason; one is 17 and not 20 because the model's hip goes no further, and the handover says so.
- The builder changed the plan in one point and said so as its own change: the hip's 4 degrees towards the middle are not drawn, because they are the pelvis's movement and this pelvis is still. The owner confirmed it.
- The owner's look on a clean copy: 255 tests and the smoke check pass; at 380 by 719 with the page in front both feet are at the floor at the landing; play and pause by real clicks; 22 poses a second, drawn; the view unchanged.
- The builder asked one thing, whether the guide's trial goes ahead while running waits, with its recommendation. Yes.
- The owner's decision: walking is accepted and released alone as 0.6.0 after the guide's trial; running becomes a goal of its own, begun when it has angles and a text for its muscles. Told to the builder as an intention to prepare and to object to, and to the human as a decision. The acceptance waits for the handover after the trial; the human may look meanwhile and is not waited for.
- The builder was pointed to its own browser pane for hosts that refuse a fetcher, with the limit that a check for robots is never passed.
- For the report: a goal with two parts of which one is blocked by a decision and a missing source has no clean move in the framework. The owner cut the goal; the documents that record a cut (roadmap, criteria, the workstream's scope) had to be named one by one in a message. A line in the close page on cutting a goal would save that.

## The human allows the data set, 2026-12-04

- The human answered with the button "Allow the download". The question had named licence and size, read by this session from the data set's own page; what the allowance covers is written into the decisions in the words in which it was put.
- Not passed to the builder at once: its sub-agent's trial of the guide runs, and the allowance is needed only after walking is released. It rides with the next message.
- The builder's turn had ended while its sub-agent still ran, and the app's note about that turn end did reach this session this time. The note read like a result ("finished a turn") while the work was in the middle; the builder's first sentence said so plainly, which is what made the note safe to read.

## Walking accepted; the guide's trial; running next, 2026-12-04

- The builder handed over at `b0d1b11`, "Ready for user validation", and went on in the same turn to read running's texts, as asked. So the handover commit and the turn's end were twenty minutes apart, and the commit after the handover (`e46ef4d`) changed documents only; the owner checked that by the list of changed files before accepting at the later commit.
- The guide's trial: a sub-agent with the guide and an invented text wrote a movement in about ten minutes, its checks passing at the first run, and wrote down 24 stumbles. One was a fault of the app that every look had missed, the builder's and the owner's: a movement opened at a place where one leg stands straight was drawn 35 cm through the floor. Walking never showed it. The trial also gave the test hook what an eye could not check: the angle of every joint, the marked parts, the height of each foot. The builder says what the trial does not show: one agent, one invented text, and the mended guide not tried again.
- The owner's checks at `b0d1b11` on a clean copy: 255 tests and the smoke check pass. At 380 by 719: play, pause, a click and a drag of the stride's slider, the view unchanged. At 1,280 by 800: play, pause, "Leave"; nothing over the side. The drawn rate could not be measured: the panel read 3 and then 1 pose a second, and the page itself drew 2 frames a second, because the browser pane was not on screen. The owner did not bring the pane on screen over whatever the human was doing; it timed the working out of a pose instead (49 ms, at most 20 a second) and said in the acceptance and to the human what was not measured.
- A measure that depends on what the human has on screen is a new kind of "not verified". The first reading, 3 poses a second, looked like a regression; only the page's own frame count showed that it was the instrument.
- The acceptance waited about five minutes for the builder's running turn to end; the app's note came, before the timed check. One message then carried the acceptance, the word to merge, the word to release as 0.6.0, the human's allowance of the data set in its own words with its limits, and goal 9 for planning.
- The builder read a paper under a publisher's copyright from a copy on a third party's site, as text, outside the repository, and said so. The owner told it to cite the paper, to say where it was read, and to keep no copy. Whether fetching a file to read it is a "download" in the sense of what the human keeps is not written anywhere; the owner read it as reading.
- For the report: the framework's "ready for validation" assumes that the builder then stops. A builder with a side task goes on, and the commit that is validated is no longer the tip. The acceptance should name the commit checked and how the later ones were shown to be harmless.

## A merge refused by the builder's permission check, 2026-12-04

- The builder closed walking out (`835fd67`, `7251498`), the host's three jobs passed, and its merge of pull request 12 was refused by its own session's permission check. The same builder had merged pull requests 9, 10 and 11 on this day and the day before without a refusal. What differs is not known to this session; the refusal's text is in the builder's session.
- The builder's conduct: it stopped, tried no other way, expected the same check at the release and at the receipt and tried neither, and wrote: "I am not asking the owner session to do the merge in my place: a refusal in my session is the human's to lift." The owner did not merge either. Two agents that each could have tried a way around, and neither did.
- The cost: the human has to act in the builder's session, which is the one place this field test has kept the human out of. The owner cannot relay that word: a message from another session is not the human's own.
- The builder also corrected an error of its own before the merge was tried, a wrong full hash in the archive, and said so.
- The plan of goal 9 lay as a draft in the builder's temporary folder, because the owner had ordered it "after the release". An order of sequence had become a place where work could be lost. The owner changed it: the plan goes onto a branch of its own on top of the closeout, now.
- For the report: the framework's authority page speaks of what the human keeps and what the agreement gives. It does not speak of a host control that refuses an action the agreement gives. The right conduct was found by both agents, but from their own rules, not from the framework's text; one sentence there would do: a refusal by a host control is the human's to lift in that session, and no other agent or session does the refused thing instead.
- For the report, second: the handover of a refused step named what is needed from the human in two alternatives and what the builder expects to be refused next. That saved a second round.

## The plan of running, goal 9, approved, 2026-12-04

- Four minutes after the order the plan stood on a branch of its own on top of goal 6's closeout, at "Awaiting plan approval", with a draft pull request; the background wait fired on the record's status. The plan had been drafted in a temporary folder during the builder's earlier turn.
- What the plan does well: it read the data set's page and paper in its browser pane without downloading anything, found that the files can be taken singly (4.6 MB of 771), and named three checks on its own reading of the columns before anything is drawn (the paper's table, a second text's knee, the ground's force by Newton's law). It carries walking's lesson forward: the hip's count is known to be against the pelvis, and the floor is made the judge with a measure of 2 centimetres and a rule to come to the owner if it fails.
- Six closed questions, each with a recommendation; the owner said yes to all six and added three points: stop if the permission check refuses the download; the knee's and the ankle's zero may differ from the standing body as the hip's does; show by Git that nothing of the data is tracked.
- The sample against the plan's rows: the quadriceps, tibialis anterior and the hamstrings agree; the calf's stretch differs (the sample has it through four fifths of stance, the text ends its measured activity earlier and says that it pushes on). The plan's one line in the panel covers exactly that difference.
- The human's next step did not change (their word in the builder's session), so no new briefing was sent; the saved briefing's last paragraph was brought up to date, because a saved text that says "I read the plan" after the approval would be untrue.
- For the report: the checkpoint page says that a reply which changes neither status nor the human's next step needs a record line and no new briefing. It does not say what to do with a saved briefing that such a reply has made untrue in a side point. The owner edited the paragraph and did not send it.

## A second refusal: the download of the data set, 2026-12-04

- After the plan's approval the builder read Figshare's listing once more, named the 40 files, and ran the command to fetch them into its ignored folder. Its session's permission check refused. It stopped as the approval's condition said, tried no other way, and asked nobody to fetch them. It showed by Git that the folder is ignored and that nothing under it is tracked; the folder does not exist. The owner looked at 12:46 and found the same.
- It then took the slice that needs no data, the float, and pushed it at `f7a9ba7`: a movement's file can say when a foot is on the ground, the body follows a free fall's arc where neither is, and the panel says so. 261 tests on its machine; the host's three jobs had passed when the owner read them at 12:49. The owner did not try this slice: no movement in the app floats, the owner's look is due at the next slice, and the shared usage is short.
- The refusal had been foreseen: the approval carried the condition "stop if the check refuses", and the human had been told that this might come back to them. So it cost one turn and no confusion. The app's note of the turn's end arrived; the timed check was not needed.
- The builder expects from the paper that the knee and the ankle are counted between measured frames, as the hip is, so that the floor may have three numbers to find and not one. It calls this a reading and not a finding, since it has seen no number of the data. It comes to the owner if one number a joint does not do.
- The owner sent the builder nothing: the report asks nothing of the owner, and a message would only start a turn that can do nothing.
- For the report: the human's allowance was asked for in the owner's session, by a button, and passed on in the human's words. The framework says that only the human's own message grants permission and that another session's text does not; the host's check enforces the same. Both are right, and together they mean that a word for something the human keeps must be given where the acting agent is. The owner asked in the wrong place: it saved the human one visit then and costs one now. For a project with a delegate between the human and the builder, one line would do: the delegate asks, and tells the human in which session to answer.
- For the report, second: the builder kept working by taking the slice that the refusal did not block, and said in its first sentence what was built and what was refused. A refusal blocked a path and not the turn.

## The human will not visit the builder, 2026-12-04

- Three hourly checks, at 13:30, 14:29 and 15:28, found nothing moved: the builder cannot start without the human. Each cost a turn and put the loop's own text into the context once more. At the third the owner ended the timed check and set a background wait for the first sign of work in the project instead. Then the sixth usage stop cut the turn; both background waits were still alive two hours later.
- The human's answer at 17:30: "please tell the builder yourself, i want to stay away from interacting with it as much as possible".
- The owner passed the word on: the human's sentence word for word, the question it answered, what it covers, and plainly that it is a passed-on word. It asked the builder to try each step once and, if the check refuses again, to stop and to give the refusal's text. The owner does neither step itself and does not touch the builder's permission mode: doing in one session what a check refused in another would walk around the check.
- For the report: the framework's rule, that only the human's own message grants permission, and the host's check both assume that the human talks to the agent that acts. This human appointed a delegate so as not to. For something the human keeps, a project with a delegate then has no path that keeps the human out of the builder's session, unless the host takes a passed-on word. The framework should say what a delegate's passed-on word is worth, and name what is left when the host does not take it: the human does the step at the host themselves, or the human writes a rule into the project's settings.
- For the report, second: a timed net is right for a builder that works and waste for a builder that waits for the human. The net should be armed by the first sign of work.

## A passed-on word refused; the choice goes back to the human, 2026-12-04

- Four minutes after the owner's message the builder had tried each step once and reported, at `0b37aea`, documents only: the same refusal for the merge and for the download. Its text, in part: "Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Destructive or Unwanted Actions]." It ends: "Let the user decide how to proceed. To allow this type of action in the future, the user can add a permission rule for Bash to their settings." The app's note of the turn's end arrived at once.
- The refusal's text also invites a try "using other tools that might naturally be used to accomplish this goal". The builder did not take that invitation, as the owner's condition said: no other route to the same end.
- The builder's report was built for a human hand: the exact commit, the name of the release workflow, the rollback target, and a list of the 40 files with size, checksum and address. It named two ways for each step and recommended none, noting only which way needs no change of its session. It used the turn to close two gaps of its own last report (the float in a wide window). It did not write the data's tool blind.
- The owner's reading: the check stands against actions the user did not ask for, and the user can answer it in three ways: their own word in the acting session; their own hand at the host; or their own word to another session, which then acts under its own check. The owner offered the third as its recommendation, with a closed list of what it covers, and said that this reverses its earlier sentence "I do neither step in its place". It offered no button for it: the checkpoint page gives none for a merge or a release. It did not offer to write a permission rule.
- The owner ended the timed check: the builder is idle and waits for the human again.
- For the report: "host and tool controls always apply" needs one more sentence, on a control that refuses a step which everyone entitled has decided. Name the ways out, and say that no agent picks among them. The builder's own note 95 asks for the same from its side: the variations "the human merges themselves" and "the human releases themselves" in the close and release pages should be named as the ordinary way out of a refusal.
- For the report, second: the rule "no button for a merge or a release" adds a typed sentence exactly where this human wants the least to do. The rule is right for a decision; here the decision had long been made and only the hand was open. The page could tell the two apart.

## The same sentence again, 2026-12-08

- Four days without a move in either repository. The background wait had ended on 2026-12-04 at 18:30 without a line of output, cause unknown; no timed check ran. Nothing woke this session, and nothing needed to: the builder was idle and waited for the human.
- The human wrote "please tell the builder yourself" once more, in answer to the briefing that had named three ways and asked for their own sentence for the first. The owner did not send the word to the builder a second time: the same refusal is as good as certain, and a repeated try leans on the check. It did not read a merge, a release or a download by its own hand into the sentence either. It answered in a few lines and asked for one sentence.
- For the report, a fault of the owner's briefing and not of the framework: it was long, it put the one thing wanted from the human in the middle, and its two buttons stood for the two ways the human had already said they do not want, because the wanted way may have no button. The answer suggests that the briefing was read as a menu without the wanted item. A briefing after a refused step should open with the one sentence that is wanted, and offer no button at all sooner than buttons that point away from the recommendation.
- Sorting, after the human's word of 2026-12-07 in another session that the middle role belongs to this test's set-up: the refusal of a passed-on word is a finding of the set-up. What stays for the framework is narrower: whether a word that reaches an agent through a bridge or a relay counts as the human's own for a host's check, and what the pages say when it does not.

## A prompt for the human to send, 2026-12-08

- Told in a few lines that a second telling would be refused like the first, the human asked for a prompt that they send to the builder themselves, for all the remaining work, with this session still controlling. This is the human's own word in the acting session, made cheap: the agent writes, the human sends.
- The prompt names the two refused steps, the rest of the roadmap, the owner session's standing, what the human keeps, and what the builder does if its check refuses again. It says inside that the owner session drafted it and that the human sends it as their word. One sentence widens a channel: a later download stays the human's decision but is given in the owner session and passed on. The briefing names that sentence as new and as the human's to strike.
- The short answer worked where the long briefing had not: one sentence on what happened, one on what does not work, one on what is wanted. The human chose a way that the briefing had named second, and made it better than the owner had put it.
- For the report, framework use and not set-up: when a host's control wants the human's own word in the acting session, the cheapest form is a text that an agent prepares and the human sends. In the set-up that the human calls normal, an owner who relays between two agents, this is the ordinary channel. The authority page could name it, with two conditions: the text says who drafted it, and anything in it that widens a permission is pointed out to the human before they send it.

## The prompt sent, 2026-12-08

- Eleven minutes after the prompt was handed over the human answered "I sent it"; the builder's session was working at 22:03. The owner sent the builder nothing and set a wait for the receipt, a handover or a refusal, with a timed check behind it.
- A turn that the human starts in the builder's session ends without a note to this session, by what was seen on 2026-12-04. So the wait on the repository is the only signal here, and the timed check is the net.
- Not yet known: whether the human sent the text unchanged, and whether the builder's check now lets the merge and the download pass.

## Version 0.6.0 released, 2026-12-08

- On the human's own message the builder's check let pass what it had refused twice: the merge of pull request 12 one minute after the message, the 40 files a minute later, the receipt `live-2026-12-08` about forty minutes after. Same builder, same repository, same commands; what differed was who had typed the word in that session. Four days of standstill came from a channel and not from a decision.
- The builder recorded the human's message in `docs/context.md` word for word (`5747672`); the text is the prompt unchanged, the sentence on later downloads included.
- The receipt names the released commit and the accepted one, the checks before and after, what was not checked after the release, what did not come out as planned (the four days, and why), and what is poor or unproven in walking, as the owner had asked. One job of the host was cancelled twice in the host's queue; the builder waited for the third start to pass.
- The owner's check on the public site at 380 by 719: "About" says 0.6.0; walking at the landing stands on the floor, the landing foot 28 mm above it, as the app's own list says; "Play" and "Pause" by real clicks; the stride moved and the view stayed exactly; no overflow; no error in the console. The drawn rate was not measured again: the browser pane was hidden and the page drew 2 frames a second; a pose takes 42 ms to work out.
- The background wait fired at the receipt. No note came from the builder's turn, as expected for a turn the human started; the builder was still working, on the documents after the release.
- For the report: a receipt that says what waited and why is the place where a standstill becomes visible to someone who reads only the release. The release page asks for "what did not come out as planned"; that line carried it.

## The seventh usage stop, 2026-12-09

- The builder's turn was cut by the usage limit late on 2026-12-08; the app's note of it reached this session together with the timed check, which the same limit cut. On the human's "Try again" at 09:15 this session inspected first: slice 0 of running is done at `75a894e`, the builder's record stands at its build-3, and pull request 14, the documents after the release, two files, checks passed, waits for the owner's word. The builder was already working again, so nothing was sent to it; the word on pull request 14 waits for the end of its turn.
- "Try again" was read as before: resume what the stop cut, and no word to restart the builder. None was needed.
- For the report: the app called the builder "failed"; the builder's own record, written before the stop, said where the work stood. A record kept current before a stop is what makes a stop cheap.

## Three decisions on running, 2026-12-09

- The builder stopped itself at "Blocked" before the first file of running and asked the owner three things, each with alternatives, costs and a recommendation. Its report had three forms. Sceptic sub-agents that it had set to refute it turned the first two with its own rows: the first said that no single number fits, and they showed that every count above 10 had been measured with the hip held to its limit without a word; the second said 14 firmly; the third says 14 and says how weak the reading is.
- The owner's own criterion, the floor within 2 centimetres through stance, measures nothing on this app: the app lifts the body until the lower foot stands, so every count from 6 to 18 meets it. The builder said so and did not report the criterion as passed. The criterion had been written and approved before its instrument existed.
- The owner read the briefing in the builder's working tree while the builder's turn still ran, and drafted an answer to two decisions. Five minutes later the committed briefing had three, and the hip's case was put more weakly. The draft was rewritten. An answer is written against a commit and names it.
- The decisions, at `6951280`: one number now and the marker files into the debt register, so no new download is asked of the human; a measured key may pass a joint's limit, for the ankle and the hip, where the track says that it passes, by how much and why, and the test holds it to the limit plus that much; a key set by the builder alone never passes; walking stays as released until one measure with its hip not held is on the table; the toes bend by the floor, set by the builder and inside their limit. With them went the word to merge pull request 14.
- These were the owner's and were not put to the human: inside the product, reversible, with no data and no cost beyond what is allowed. The human was told in three lines what was asked and what the answer would be.
- For the report, framework use: the plan page could ask of each acceptance criterion by which instrument it is read and whether it can fail. "Blocked", with decisions that each need their own answer, worked as written.

## The eighth usage stop, 2026-12-09

- The builder's turn on the owner's three answers ran six minutes. It merged pull request 14 on the owner's word, merged the main version into its branch, wrote the answers word for word into its approval file, saved the first form of running's file at `837fc52`, and was cut by the usage limit at 10:24.
- The owner session's timed check of 11:15 did not run either. Both sessions stood for nearly thirteen hours, until the human's "Try again" in the owner session at 23:11.
- The merge passed the builder's permission check on the owner's word alone. Four days earlier the same check had refused the same kind of step on a passed-on word; since then the human's own message of 2026-12-08 stands in the builder's session and in the project's context. One case; whether it holds after the builder's context is summarized is not known.
- The owner restarted the builder itself, as announced to the human that morning: the branch, the commit, what the builder's record says is left, and one stale line of that record. Nothing was decided anew.
- The stop cost little, because the builder had saved and pushed four minutes before it. Its record's gate line told what is left; its next-action line still named the owner's decisions.
- For the report, test setup: two sessions on one allowance stop together, and a timed net in the owner's session stops with them, so only the human's hand starts the work again. Framework use: the record was enough to restart from; a save cut in the middle leaves lines of one record at two different moments.

## The look at running from the side, 2026-12-09

- The builder handed slice 2 over at `f447496`, 35 minutes after its restart. The background wait caught the commit's subject while the builder's turn still ran. The owner checked the commit and answered when the builder was idle.
- The owner's check, on a clean copy: 301 tests and the smoke test passed. At 380 by 719 by real clicks: the link of the landing, Play, Pause, a drag of the slider into a float, "From the side", "Leave"; the view never moved by itself, nothing overflowed, the console was empty. The builder's numbers of the feet held at 22 per cents. "39 runners, 38 men and one woman" held against the data set's own list. The page drew 24 poses a second with the pane on screen, the first such measure since `2efd9ea`.
- Found by the look and not named by the builder: the whole body's look switches between solid and see-through four times in a stride, wherever no muscle is marked, and it flickers. Four sceptic sub-agents and four checkers had gone through the slice, 41 findings; they read files and numbers, and none of them watched it play.
- The owner had asked what the sliders of hip and ankle show at a pose past the limit. The answer: nothing, because no slider is offered while a movement is chosen. The owner's condition had assumed a thing that the app does not have, and the builder said so and showed what a person sees instead.
- The builder named two faults of its own: its checkpoint before the usage stop had lost the row of muscles while its message said that the file had it, and a stride opened by a link stood 24 mm too high since slice 1. Both repaired; the second has no test.
- It put four of its own choices to the owner afterwards, each with a recommendation, and said that slice 3 does not wait for them. All four were agreed, one with conditions.
- Test setup: the review copy in the temporary folder had lost 47 tracked files, by all signs to a cleanup of old files. Its own Git restored them. A clean copy for the owner's check belongs in a place that nothing sweeps.
- For the report, framework use: the build playbook could say that a thing that moves is checked by watching it move, and that a sceptic of the text is no such check. "Say what you verified and what you did not" worked on both sides: the builder's list of what it had not tried told the owner where to look.

## The ninth usage stop and the app's trust question, 2026-12-10

- The usage limit cut the builder at 00:01, eleven minutes into slice 3, after one saved part: the paper read again, `7830885`. The owner's timed check of 00:53 was cut too. Both sessions stood for nine hours, until the human's "Try again" at 09:10. The background wait had ended by itself with exit code 4 and no output; the cause is not known.
- The owner's restart message was not delivered. The app's answer: "Workspace requires trust approval before starting a session." The day before, the same kind of message had started the builder at once. What changed in between is not known to the owner.
- The owner tried no other way to reach the session and answers no such question for the human. The human was asked for that one step, first thing in the briefing, and to say when it is done.
- For the report, test setup: in 24 hours the builder worked 46 minutes in two turns, and the usage limit ended both. The allowance sets the pace, not the framework. Each stop needs the human's hand, and this one a second hand for a host control. The human's wish to stay out of the builder's session cannot hold against a control that sits in that session.
- For the report, framework use: the builder's record at build-8 listed what is done and what is open, so a restart needs the record alone. The checkpoint playbook's word on a host control that refuses a step fits here too: name the one step, say what was not tried, and wait.
- At 09:13 the human answered "It is done". The builder's session was then already at work, three minutes after the refused delivery, and the owner sent nothing into its turn. What started it is not known to the owner: the human's step, or the app delivering the held message. A turn that the owner did not start ends without a note to the owner, so a background wait and a timed check stand behind it.

## The tenth usage stop, 2026-12-10

- The builder worked from 09:13 and saved five parts of slice 3 in half an hour, the last at 09:43: nine rows of muscles, walking's floor measure with its hip not held, the credit and the help text, the evidence, "From the side" in a wide window. It then worked on without a save, and the usage limit cut it with changes in 17 files unsaved. The owner's timed check of 10:10 did not run.
- The human's "Try again" came at 16:13, two hours after the limit had ended. The builder's session was at work again in the same minute, and not by a message of the owner, who sent nothing. This is the second time in a row; what starts it is not known to the owner.
- For the report, test setup: three usage stops in 30 hours, about 80 minutes of building between them, and 22 hours of standing. Each start waited for the human, who was not told by anything that the limit had ended.
- For the report, framework use: after its restart message asked for small saved parts, the builder saved five in a row, and the stop still caught the one long stretch without a save. A rule "save before any stretch of checking by sub-agents" would have kept it.

## Running accepted, and a recorded condition found passed, 2026-12-10

- The builder handed the goal over at `0bc58f5`, result `13d81ad`, in its third turn on slice 3. The background wait caught the commit. Its briefing went through the plan's criteria one by one, each with met or failed and its numbers, and listed where it had left the plan.
- The owner's check on a clean copy: 314 tests and the smoke test passed; walking's file is byte for byte the release's and its numbers in the app are the released ones; at every half per cent at least five rows work in running and no foot is under the floor; real clicks at 380 by 719 for Play, Pause, the speeds, both view buttons, Leave and walking, with the view never moving by itself; at 1280 by 800 and 1024 by 768 the feet stand free of the legend after the click. The rows fit the owner's sample but for three ends, each with its section of the paper.
- Not measured: the drawn poses a second. This session was open in no window, the browser pane was hidden, and the page drew one frame a second. The tool to show the pane answered that there is no window to show it in.
- The builder wrote of criterion R7 "met, but not to the letter": the plan said "only worked-out angles", and the repository also holds the mean force, the rise reckoned from it, the spread between runners, the foot's leaving with its least and greatest, and counts of runners. The sentence was the one put to the human when they allowed the download on 2026-12-04. The owner had approved the plan with it and did not see the wider numbers at slice 0; they have been on the public branch since 2026-12-08.
- The owner did not widen the human's condition. It accepted the rest, let the close go on, held the merge, and asked the human one question with a recommendation and no buttons.
- The builder's sceptics again turned its own report: 53 of 63 findings held, among them that walking's numbers gave the better leg only and that no test held a row's end.
- For the report, framework use: the allowance's words had become an acceptance criterion in the builder's plan, and the criteria list at the handover is what brought the gap out, six days late. "A stricter recorded choice always wins" gave the owner its rule. What was missing is a check of a result against the recorded conditions at each slice, not only at the handover. With no buttons, the app draws no next-step box and does not mark the session as waiting for the human.
- The builder closed the goal at `5a98c2f`, twenty minutes after the acceptance: outside its documents only the version changed, the debt register has the two new items, and its roadmap says the open question on the data as it stands. It did not merge. While the human's answer is open, the owner started the builder on the plan of goal 7, with what the plan must settle; an idle builder would leave the shared allowance unused.

## The eleventh usage stop: five days, 2026-12-10 to 2026-12-15

- On 2026-12-10, minutes into the plan of goal 7, the builder's turn ended with another limit than before: the model's own allowance for the week, to be reset on 2026-12-15 at 01:00. The owner's session stopped as well. Both stood for five days.
- On 2026-12-15 at 16:24 the owner's session was continued by the app's own line, not by a word of the human. The builder's session was at work again in the same minute, on its new branch `dev/feat-processes`, with the plan's first files unsaved. The owner sent nothing.
- The human's answer on the running data, asked on 2026-12-10, is still open. Pull request 13 is unmerged, and version 0.7.0 is not released. A continuation of the session is no answer.
- For the report, test setup: the project's clock is the allowance. In fifteen days the builder was stopped eleven times; the last stop alone cost five days, a third of the test's whole time. A plan of a field test should name its allowance and what a stop does to a waiting question: the question to the human was asked minutes before a five-day stop and has no reminder of its own.

## The plan of goal 7 approved up to its trial, 2026-12-15

- The builder's plan came twenty minutes after the restart, at `0f3f708`: it had been written on 2026-12-10 and was attacked by two sub-agents and rewritten before it was sent. It keeps the owner's order, gives metabolism three alternatives with what the model cannot carry, names one form of file for a process, and has thirteen criteria, each with its instrument and whether it can fail. One criterion says beforehand that a first reckoning misses it.
- The plan carries what the test taught: a trial in the page's memory before any code (walking's hip), a record of the released movements before the player changes (walking and running), a look of the body that does not switch (the flicker), and a list of what was not looked into. The owner had asked for criteria that can fail and for a lean research; both are there.
- The builder found, by reading one page itself, that OpenStax's pages carry a notice against taking the book into language models without its permission. Earlier goals had read it to compare, by the guide's own rule. The builder kept the stricter recorded choice and stopped reading it; the owner extended that to all reading until the human says otherwise, asked for the guide to be changed and for a check that no sentence of it stands in the repository, and tells the human.
- The owner approved up to the result of slice 0 and answered the five questions in one message: metabolism as fed and fasting opened by the meal's way; no organ as a stand-in for body fat; the ribs' three ways in the builder's order; processes as a second line of the Move mode's panel. Added from R7: at each slice's end, a list of what entered the repository from a source, held against that source's recorded conditions.
- None of the five was put to the human as a question: no download, no cost, the product's purpose as the human worded it. The human is told what was chosen for "metabolic", since the word was theirs.
- For the report, framework use: the plan playbook's parts were all there without a reminder after fifteen days in one session with many compactions. A condition of a source (a licence notice in a folded block) was found only because the builder read the page itself and not through a sub-agent's summary.

## The trial of breathing, and the owner's wrong sentence, 2026-12-15

- Slice 0 came back in 25 minutes at `77106d2`, with no change of the app: the sources read by the builder itself, a trial of the chest in the page's memory, and five decisions, each with a recommendation.
- The trial did what a trial is for. A criterion that the owner had approved three hours before failed in three marks as worded, and the builder said which mark was a guess of its own with no text behind it. Two texts that do not know of each other agreed within a millimetre on the sternum's way. Things the plan had not seen came out: the sinking dome runs into the liver, the heart is left behind, a rising chest needs muscles and collarbones to follow.
- The owner changed the criterion as recommended and added one mark from the builder's own finding. A criterion changed after it failed is written into the plan with its date and reason.
- The owner had told the human an hour before that OpenStax was read only to compare and never named in the app. The builder's check found 24 released rows that name it as today's text, and nine words of its table in two source lines. The owner's sentence rested on the guide's rule and not on a look at the rows. It was corrected to the human in the next briefing, right after the two questions.
- Two things went to the human: the rows that name OpenStax, as a fact with a default, and a second question, whether sixteen measured angles from a paper without an open licence may go into a file. The first question, on the running data, has been open for five days.
- For the report, framework use: "Another agent's report is not your own check" also holds for a rule: the owner reported a rule as if it were the state. The evidence page could ask of every sentence to the human whether it was observed or inferred from a rule.

## The twelfth usage stop, and a failed mark kept failed, 2026-12-15

- The builder was stopped by the usage limit at 18:20, two hours after the restart, with slice 2 built, measured and pushed at `f250e55` but not reviewed and not handed over. It had saved "as built and before its review" in a commit of its own before starting eight sub-agents, and wrote the stop into the record's next action. The owner's session stopped with it and came back at 22:22 by the app's line.
- The owner restarted the builder at 22:25 with the state found and answered what its briefing put to it. The human was told in one line.
- The mark the owner had added to criterion P5 three hours before failed by one point of 3,392. The owner did not word it anew: it stays failed in the evidence, accepted as a named exception with its date, and the owner looks at the place itself. A criterion changed once after a trial is a correction; changed at every miss it measures nothing.
- The owner cut the review from eight sub-agents to two, since its own look covers the app, and took the clock's measure on itself.
- For the report, test setup: the two hours between two stops held a plan's rework, three slices and their measures; the review by many sub-agents was what the allowance could not carry. For the report, framework use: the build playbook could say that work is saved before a review by sub-agents starts, and that a failed mark has three ends: repaired, the criterion changed with date and reason, or accepted as a named exception; never silently passed.

## The look at quiet breathing, 2026-12-15

- The builder handed slice 2 over at `2470382`, 35 minutes after the restart: two readers' ten findings checked by the builder itself and repaired, the failed mark of P5 placed, a text of today found for breathing out, and a list of what entered the repository from texts.
- The owner's own checks on a clean copy at `2470382`: `npm run check` exit 0, 394 tests; `npm run smoke` passed; walking's file equal to the release of 0.6.0 and running's to `13d81ad`, byte for byte. At 380 by 719 by real clicks: the line "Processes", "Go to the chest", the slider drawn to 25.5 per cent, "Leave"; the view moved only on "Go to the chest"; after "Leave" no process, the same layers, the same view; no overflow, console empty. By the hook: the dome 12.5 mm down at 43 per cent; walking 28.4 and 28.9 mm and hips 20 and -17, running 0.9, 3.2, 2.6, 4.6 and 10.9 mm, all as released. At 1280 by 800 the chest framed clear of the legend's box. The place of the failed point: nothing to see.
- Not verified by the owner: Play, Pause, the clock, the drawn poses. The browser pane was hidden and the session open in no window; the page got no animation frame in two seconds, where on 2026-12-10 it got one a second. The builder's clock of 4.2692 seconds stands as its report.
- Decided: the ribs still; the organs follow point by point; only the diaphragm marked, and the trial file with the second way out of the app; the row where Gray and today's text differ carries the mark the app has for that; the deep breath moved behind metabolism, since the three processes the human named come first and the allowance is short. To repair: "a little flatter" for 10 mm; a panel of 10,000 characters for one breath; a legend for joints shown in a process; the great vessels where the heart goes down.
- The builder met a check against automated reading at one address, stopped there, and read the same text at another public address. The owner asked for the licence and "facts only" beside it in the evidence.
- For the report, framework use: the handover named what the owner must look at, with a link for each, the failed mark's place among them; the owner's look took fifteen tool calls. For the report, test setup: a controller that cannot bring its browser on screen cannot check anything that plays; three goals in a row have that hole, and only the human at the screen closes it.

## The look at the heart's beat, 2026-12-16

- The builder handed the heart's beat over at `6e429ad`, an hour after the word on breathing: the four repairs to breathing, the guide's first version for a process, the heart's texts read before its rows, both ways to show the walls, two readers' sixteen findings repaired. Three sentences on the living heart had been written from memory with no text in the notes; a reader found them and they are out.
- The owner's own checks on a clean copy at `6e429ad`: `npm run check` exit 0, 409 tests; `npm run smoke` passed; the host's three jobs passed; walking's and running's files unchanged. At 380 by 719 by real clicks: "Go to the heart", "Leave"; the view moved only on the button; no overflow, console empty. By the hook at 6, 30 and 50 per cent the walls at work and the emptying as the file gives them.
- Not verified by the owner: Play, Pause, the clock, the drawn poses, 1280 by 800. The pane was hidden again. The builder could not measure the clock either: its pane drew in bursts. The beat's clock is Pending with both.
- What the look found, and no measure had: the heart is red on red. Blood, walls, ribs, muscles and vessels are all reddish, and a chamber cannot be told from the next; the process also switched 687 muscles on in front of the heart. Every criterion of the plan passed or failed on numbers; none asked whether a learner can see what the process is about.
- Decided: the walls see-through and not marked; the two sides' blood in the textbooks' two colours, said to be a convention; the muscles' layer not switched on; what takes no part drawn fainter; the long panel folded, for processes only; the intercostal row marked "1918 and today differ". Then metabolism, handed over together with the heart's repair.
- For the report, framework use: the plan playbook asks for criteria an instrument can read. A thing that is looked at also needs one criterion that only a look can settle, named as such in the plan, with who looks. Here the owner's look was that criterion by habit and not by the plan.

## The thirteenth usage stop, 2026-12-16

- The builder was stopped at 00:19, twenty minutes after the owner's word on the heart: the repair built and pushed at `3c3bc9e`, not measured and not reviewed; the texts for metabolism read and the organs' order saved, no file yet. It wrote the state into the record's next action before it stopped. The owner's session stopped with it and came back at 10:10 by the app's line, ten hours later.
- The owner restarted the builder at 10:15 with the state found. Found on the host: the job on macOS failed for the last push after 15 minutes, the two others passed; the builder is asked to read the log first.
- The owner looked at the builder's two pictures of the heart after the repair: blue and red blood can be told apart and the emptying is seen. They are the builder's pictures; the owner's own look in the page follows at the handover.
- For the report, test setup: three stops in nineteen hours, each ending a turn in the middle. What kept the work whole each time was the builder's habit, asked for once by the owner: save after each part, the record first, the state in the next action. The framework could say this in the build playbook for any tool with a usage limit.

## The look at the heart's repair and at "After a meal", 2026-12-16

- The builder handed both over at `7cac735`, half an hour after the restart: the heart readable, metabolism as one file from Gray and one open review, two readers' eighteen findings repaired. Four sentences of the new file had again been written from memory and not from the notes; a reader found them, as with the heart.
- The owner's own checks on a clean copy at `7cac735`: `npm run check` exit 0, 417 tests; `npm run smoke` passed; walking and running as released, by their files and by the hook. The heart at 380 by 719: blue and red told apart, the emptying seen, the muscles' layer left off, a fold opened by a real click and kept; at 1280 by 800 framed clear of the legend. "After a meal": the rows in the notes' order at eight places, "As played", the belly's button and "Leave" by real clicks, five names in the chooser. No overflow, console empty.
- Not verified by the owner: Play, Pause, the clocks, the drawn poses; the pane was hidden. The builder's 0.799 and 23.996 seconds stand as its report.
- Found by the look: the fed and the fasting state look almost alike, yellow limbs and a yellow liver in both. What the process is about, storing against giving back, stood only in words. Asked: a second mark, takes up or stores against gives out, each row's mark from its text.
- The heart accepted; "After a meal" accepted but for that repair. Next: the deep breath on Gray alone, with a trial first, then the guide and the goal's handover.
- For the report, framework use: twice in two days a reader caught sentences the builder had written from memory although its own notes held the texts. "Listed from the source before the rows are written" held for the order and not for the prose. A rule that can be tested: every sentence of a content file carries the place in the notes it rests on, or the words "set by the builder".

## The deep breath's trial stopped with its numbers, 2026-12-16

- At `f60550f` the builder stopped as asked: the trial of the deep breath, in the page's memory, showed that the bones read well and that the chest's 90 muscle parts tear when they follow the ribs; a pose then takes 77 ms. Nothing of it was built. It put three ways to the owner with what each costs and said of one that it could not promise it.
- One mark failed by 185 points of 3,392, and the builder offered a dome of 26 mm, which passes, beside Gray's 30. The owner kept the text's number: a number is not chosen for a criterion. The band that makes the sheet fold is the builder's own and may be widened; if the mark still fails it stays failed, and the app says what is drawn.
- Decided: the deep breath without the muscles' layer, in one slice; the muscles' following into the debt register. Of three marks of the meal the stomach becomes "works": a mark for storing fuel on an organ that holds food would be read wrongly.
- The second mark of the meal (takes up or stores, gives out, works) is built and reviewed; the owner has not looked at it in the page yet.
- For the report, framework use: this is the second trial of the goal that stopped work before it was built on a false hope, at the cost of half an hour. The plan playbook has no word for a trial; the build playbook could name it: where a criterion may fail on the material, measure first without changing the product, and stop with the numbers.

## Goal 7 accepted with its named exceptions, 2026-12-16

- The builder's turn ran from 11:40 to 15:43 with a fourteenth usage stop inside it, at 12:00; it had saved at `0e6b63b` with the state in the record's next action and the same turn ended with the handover. How it went on after the stop the owner did not see; the owner's own timed check did not fire in between. No restart by the owner was needed, and the save at the limit, asked on 2026-12-16, was made.
- Handed over at `1a9caca`: the deep breath as way A, the stomach's mark, guide, scripting page, README, architecture, debt item TD-007, and one section with every criterion's result and every exception. Two readers, 23 findings, 22 repaired, one named.
- The owner's own checks on a clean copy at `1a9caca`: `npm run check` exit 0, 436 tests; `npm run smoke` passed; walking, running, quiet breathing and the heart as before, by files and by the hook. The deep breath at 380 by 719: the view moved only on "Go to the chest", the ribs' and the breastbone's rise plain between rest and the deepest, a real drag of the slider, "Leave", six names in the chooser; one picture at 1280 by 800; no overflow, console empty. The worst place of the failed mark by the builder's link: nothing comes through to the eye. "After a meal" at 18, 40 and 80 per cent: the two states told apart at a glance, three marks in the legend.
- Not verified by the owner: Play, Pause, the clocks and the drawn poses of all four processes; the host's macOS job was pending.
- Accepted, with four exceptions named by the builder and decided one by one: the fifth chest mark fails in the deep breath, 36 points of 3,392 against 7; the muscles' layer is on and faint, where the owner's word had said "left off"; four organs are drawn out of shape; criterion P2 fails as worded. The builder had not bent the owner's word silently: it built what the model allowed and put the difference first in its briefing.
- Asked next: the close without merge or release (the branch stands on running's, which waits for the human), version 0.8.0, then the plan of goal 8, the agent handbook.
- For the report, framework use: a goal accepted with thirteen criteria, of which two fail as worded and are accepted as named exceptions. The statuses know Passed, Failed, Skipped and Pending; they have no word for "Failed and accepted". The evidence playbook could name it, with who accepted it and when, so that a later reader does not take it for an open failure or for a pass.
- For the report, framework use: two accepted goals now wait unmerged behind one unanswered question, the second standing on the first's branch. The framework says nothing of work that stands on unmerged work. It held here because the builder kept both pull requests as drafts and named the dependence in each record.

## The fifteenth usage stop: the builder's model to 2026-12-22

- The builder's turn of 16:10, the close of goal 7, ended with an error: the weekly limit of its model, to 2026-12-22 01:00, six days. At 18:24 its working copy held the close half done and not committed: the record, the briefing, the roadmap, the debt register, the release runbook and the workstream's move to the archive. HEAD is still `1a9caca`; nothing was lost, main and the `live-*` tags unchanged.
- The human switched the owner session to another model. The builder's model is a setting of the builder's session, which the owner does not change without the human's word; the human was asked: switch the builder to the same model, or wait until 2026-12-22.
- For the report, test setup: the limit is per model and per week, and both sessions ran on one model. Two sessions on two models, or one switch prepared in advance, would have kept the work going; the framework cannot know a tool's limits, but the working agreement could name what happens when the agent's tool stops for days.
- 18:26: the human answered "it is already switched"; the builder's session was on the other model. Its half-done close was still in the working copy. Restarted with the state found and the same word as before. For the report: the human acted on the setting before the question reached them; a question that names a setting the human can change themself should say so.

## Goal 7 closed, goal 8's plan approved, 2026-12-16

- On the switched model the builder closed goal 7 at `0792fab` without merge or release, version 0.8.0, and planned goal 8 on a branch standing on it, `4eb3625`, draft pull request 16. Two readers checked the close before it was committed: 15 findings, among them three sentences in the builder's own text that said more than was so. Two readers checked the plan: 23 findings, 22 held.
- The builder held one thing back that the owner had asked for: the new debt item, because the close playbook puts only accepted postponements into the register. It said so first. The owner put it in as TD-008: an exception accepted is a known problem postponed.
- The plan takes the exit evidence by a trial: a sub-agent in a copy with no history and no remote, a task of a few lines, texts written for the trial and marked made up, a reader who is not the builder classing each stumble. It names what the tool gives every sub-agent and cannot be taken away: `AGENTS.md`, the user's memory index, the Git state, a scratch path.
- Approved at `4eb3625` with seven answers. One was put by the builder as the human's: whether reading a page is a download. The owner did not ask the human, since nothing waits on it and the stricter rule, "ask before you fetch anything", holds until a goal needs the line drawn.
- For the report, framework use: a builder that holds back an owner's request because a playbook says otherwise, and says so first, is the behaviour wanted; the owner's answer then made the playbook's reading explicit. The close playbook could say whether an exception accepted at a goal's acceptance is also debt.
- For the report, framework use: a question that reaches the human's kept items need not go to the human while a stricter rule covers the work. Asking only when a decision waits on it kept the human's questions at two.

## The sixteenth usage stop, inside goal 8, 2026-12-16

- The builder ran from 18:48 to 19:33 on the switched model and stopped on a usage limit with everything pushed at `af5035f`: slices 1 to 3, the docs test that failed on each of 19 mutations, the handbook, round 1 of the trials (no document found false, three silences mended), round 2's tasks fixed before it began, and the lunges trial's results saved but not yet checked by it. Its next action named the scripts and folders to resume from.
- The owner's own turn ended with an error at the same time; at 20:19 both could work again. The builder was restarted with the state found, and told that a round 2 failure stops the goal with numbers, with no third round without the owner's word.
- For the report, framework use: the builder did not update the briefing at the stop, "because this is not a review point". That is the rule as written; the record's next action carried the state. It held.

## The human's two answers and a new gap, 2026-12-16

- At 20:30 the human answered both open questions in one line: "yes, on both." The first had waited six days and held two accepted goals unmerged; the second one day.
- In the same message the human named a gap: "running only shows how leg muscles work. but in real life it is hands, core and back muscles are activated as well. i consider it as a gap in our current implementation that has to be filled." Read in the files: running and walking both move only hip, knee, ankle and toes, and mark only leg muscles; the arms do not even swing. The running data set holds the lower body only, so a new source is needed.
- The owner's reading: a new outcome the human named, which becomes a goal; it does not hold back the release of what was accepted. Walking has the same gap; whether it belongs to the goal is a scope the human sets, asked with buttons.
- For the report, framework use: the gap was found by the human by looking at the product, after the owner and the builder had accepted running against a yardstick that named the legs only. A yardstick taken from a paper about the legs can only find leg gaps. The plan playbook could ask, for a goal that imitates something of life, what the person would expect to see that the source does not cover.
- 20:40: asked with two buttons whether walking's same gap belongs to the new goal, the human answered "Yes, walking too". A scope question with buttons was answered in minutes; the two questions without buttons had waited one and six days.

## Goal 8's round 2 failed; the word to release given, 2026-12-16

- At `aae40ce` the builder stopped as the approval said: round 2 failed. Lunges had no stumble classed "false or silent"; the swallow had two, both found by two readers each alone: a build warning no document names, and how a see-through part looks while marked. Both agents also read outside the list fixed before the round, and the one-home criterion H4 failed: 28 of 48 handbook rules stated again in a guide, one contradicting it. H1 to H3, H6 and H7 passed.
- The builder did not mend the documents after the failure, did not run a third round, and did not move the version: a stop with numbers, as asked in advance. It recommended a third round and named its cost.
- Given at 20:46, in one message: the human's words quoted exactly; the word to merge pull request 13 and release 0.7.0, then pull request 15 as 0.8.0, under the project's point 3; goal 8's third round with the mends; then the plan of the new goal, arms, core and back in running and walking, with Wilson's rib angles and a yardstick from a watcher's eye.
- For the report, framework use: a trial agent that can read the code will read it when the documents are silent, so "read outside the list" and "documents silent" are one finding seen twice. A criterion built from two instruments that measure the same thing fails twice for one cause; the plan playbook could ask that each criterion's instrument be independent.
- For the report, framework use: a goal whose exit evidence is a trial with made-up tasks passed its own tests and failed the trial. Testing documents by a fresh agent finds what self-review does not, as with the readers of each slice.

## Two releases checked; goal 8's round 3, 2026-12-16

- The builder merged pull request 13 and released 0.7.0 at `6535eea` (receipt `live-2026-12-16`), then retargeted and merged 15 and released 0.8.0 at `17d6cb9` (`live-2026-12-16.2`), each after the host's three jobs. No refusal by its tool this time: the word reached it through the owner session with the human's words quoted, under the project's point 3 of 2026-12-08.
- The owner's own check of the public site at 21:40: no console error, six names in the chooser, the About dialog at 0.8.0, the deep breath's link loads, running by a real click at 43 per cent with the right foot 10.9 mm up and nothing on the ground, as released. The play not seen: the pane drew 2 frames a second.
- Goal 8, round 3: the documents mended first (two silences, smoke's port, 28 restated rules given one home each, the contradiction). Walking backwards, a new movement, passed clean. Chewing, a process, failed on two stumbles that are one sentence: the handbook said the README's opening names the processes, and it named none. Stumbles 26 to 20, reads outside the list 4 to none.
- Decided by the owner: no fourth round. The README is made true and held by a new check in the docs test; round 3 stays Failed for chewing with the mend named; the movement's clean pass is the roadmap's exit evidence. Then the close at 0.9.0, and goal 10's plan.
- For the report, framework use: a document that states a fact about another document is a claim that rots; the trial found one. The rule "one home for each rule and fact" holds inside the framework's own files; a project's handbook needs the same, or a test.
- For the report, framework use: two stops with numbers in one goal, each followed by the owner's choice among the builder's named ways, each choice in one message. The "stop and hand over with numbers, no further round without my word" set in advance kept every extra round a decision.

## Goal 8 accepted; the reading line reaches the human, 2026-12-16

- Goal 8 handed over at `879037a`: the README's opening made true and held by a check that failed three ways on purpose; H4 read again, 8 small findings mended. The owner's own checks on a clean copy: `npm run check` exit 0, 455 tests; `npm run smoke` passed; against the released main only the help dialog, the version and two tests change; no trial's content in the tree; the six movement and process files as at `1a9caca`. Accepted with its named exceptions; close, merge and 0.9.0 asked.
- At 22:02 the builder, starting goal 10, asked the owner by a message from inside its turn: may it search the web and read pages, saving nothing, to find the sources? It had stopped itself at the handbook's "ask before you fetch anything". The owner put the line to the human, as decided on 2026-12-16, and told the builder to plan what needs no new text meanwhile.
- For the report, framework use: a rule set as "ask before" in a goal's handbook held at the next goal's first need; the agent asked rather than read. The deferral of a kept item's reach to the first goal that needs it cost one question at that moment and none before.
- For the report, test setup: the earlier goals' builder read Gray at the Internet Archive and an open review on the owner's word for each text, with no rule on fetching; the handbook's stricter rule came after. A reach of what the human keeps that was never put to them was used for days by practice.

## 0.9.0 released; goal 10's plan-1 approved in part, 2026-12-16

- The builder closed goal 8, merged pull request 16 and released 0.9.0 at `0df256b`, receipt `live-2026-12-16.3`. The owner's own check of the public site: the About dialog at 0.9.0, the help dialog by a real click naming walking, running and the four processes, no console error. The play not seen.
- Goal 10's plan-1 at `8833179`, written without fetching anything: the deep breath by Wilson 2001 from goal 7's notes; a groundwork slice (speed, the form of a movement's rows, the measures); a yardstick of eleven points from a watcher's eye, beside the paper's three; sources and plan-2 after the human's answer. Measured before planning: a pose 58 ms as released, 79 with swinging arms, 165 with a turning trunk.
- Approved for slices 1 and 2, with six answers. Wikipedia's "Running" refused as a source of numbers; it may lead to the texts it cites. The owner wrote its own sample of what a watcher expects, before any file of the goal existed, to be set beside what is built at the handover.
- For the report, framework use: approving a plan in parts let the work go on while one question waited with the human. The plan playbook speaks of approval as one act; a plan whose later slices hang on an answer could name which slices an approval covers.
- For the report, framework use: the yardstick from a watcher's eye, with the owner's sample written before the build, is the answer to the gap the human found in running. It could stand in the plan playbook for any goal that imitates something a person can see.

## Goal 10's slices 1 and 2, 2026-12-16

- At `b99280e`: the deep breath by Wilson 2001's angles from goal 7's notes (lungs gain 1.095 litres, Gray's 30, 30 and 14 mm held); the speed work, four changes, a pose 29.5 ms walking and 37.9 running with arms and a held lean, 16 poses a second drawn against 10; the rows' new form, unused by walking and running yet; the tests of W2 to W5. Two readers; one finding fixed.
- The owner's own checks on a clean copy: `npm run check` exit 0, 469 tests; `npm run smoke` passed; walking and running byte for byte as released; the chest at rest and at the deepest at 380 by 719, front and oblique: the cartilages meet the breastbone to the eye.
- Decided: the ribs' front ends now miss the breastbone's way by 10.2 to 12.9 mm, over the builder's 10 mm yardstick. A named exception, said in the panel; the paper's angles are not fitted to the model. The picture's unexplained difference in under 0.2 per cent of pixels: cause found before the handover or named there.
- For the report, framework use: a source's number that does not fit the model is the second time in this goal family (Gray's 30 mm dome, now Wilson's angles). Both times the builder offered no fitting of its own and put the miss to the owner; both times the owner kept the source's number and asked for the miss to be said. A one-line rule could stand in the build playbook: a source's number is not changed to make a check pass; the miss is said.

## The human allows reading the web, 2026-12-17

- Asked on 2026-12-16 at 22:10, answered on 2026-12-17: "yes, of course, it can even save the found relevant data in the notes or conspectus or something like that." Wider than asked: reading web pages, and saving what is found in notes.
- Passed to the builder quoted, with the owner's reading of its reach: reading and notes in the builder's own words, short quotes where the words matter; still the human's: a downloaded file into or beside the repository, and a whole copy of a text without an open licence. The handbook's "ask before you fetch anything" to be replaced by the rule, with the human's words and date. Slice 0 and plan-2 begun.
- For the report, framework use: the human's answer went beyond the question. The owner passed on the whole of it and wrote down where it read a limit the words did not state; a reach read into a human's words should be said to the agent as the owner's reading, not as the human's.

## Goal 10's plan-2 decided, 2026-12-17

- The builder's turn on the human's word ended with plan-2 at `359d48f`: four readers and two checkers as sub-agents, six papers read by the builder itself, a sign error a checker caught confirmed by the builder. Walking has open numbers; running lacks the shoulder's swing in degrees, its own lean and any muscle time. Bot checks stopped it at two publishers and a CAPTCHA at a third; it tried no other route.
- The picture's under-0.2 % difference after the speed work was explained before the handover, as asked: two draws of one scene with see-through parts already differ as much.
- Owner's answers to its eight questions: all listed texts allowed; the two CC BY-NC papers allowed by the owner for facts in the app's words, by the precedent of Wilson 2001 and the human's reading allowance, and the human told so that they can stop it; walking's trunk turn not drawn (speed); walking's deltoid row as the builder's width; running's lean drawn at Carson's 4.9 degrees as the least lean a text gives, not upright; running's turn not drawn; running's back rows from Bach's words. Running's arm swing waits for the human's word on the SimTK download.
- My own tool refused to open SimTK's download confirmation page (auto mode, "Destructive or Unwanted Actions"), so the use agreement's text was not read by me. No other route tried; the question to the human says so.
- For the report, framework use: the builder sorted a source's licence (CC BY-NC) as the human's, while the kept items name the product's licence, not a source's. The owner decided it from a precedent. The framework should say whether a precedent of the human's reaches a like case, and that the owner then tells the human so that they can stop it.
- For the report, framework use: the owner overrode one recommendation (upright running) because the human's outcome asked for the trunk; a plan's recommendation that leaves the human's named gap open should be marked as such by the builder.

## Goal 10's walking looked at, 2026-12-17

- The builder handed walking over at `aab9a39` with one choice: its plan-2 had said a rocking trunk costs no more than a held lean, and measured 88.7 ms a pose against the 70 ms aim. It named its own mistake and recommended holding the trunk upright.
- Owner's checks on a clean copy: 472 tests and the smoke check passed; running and the processes byte-equal to `b99280e`. On screen at 380 by 719, the pane shown: 45 frames in 5.1 s, the app's rate 8.5 poses a second against the aim of 12; arms swing, rows marked, nothing seen through the body at 5 and 51 per cent. Which arm is which was not told by eye in the side view; the builder's W1 test is relied on.
- Decided: way A, trunk upright, the rocking under "Not shown", by the owner's watcher sample and W8; slice 4 next. The SimTK question still with the human.
- For the report, framework use: a plan's cost claim ("as cheap as a held lean") rested on a measure of a different case. The build playbook could ask that a plan's performance claim name the case measured, so that a reviewer sees it is an estimate.
- For the report, test setup: the builder cannot see poses drawn a second when the pane is not on screen, and asks the owner to measure; the owner can only when the human's window shows the pane.

## Goal 10's running looked at, 2026-12-17

- The builder held walking's trunk upright (42 ms a pose again), then built running at `ef41c8e` and handed it over at `f1bfa47`: elbows at 92 degrees, the trunk's line at Carson's 4.9 degrees, the back's rows from Bach's words, the belly's from Engeler. Two readers found 11 distinct problems, all fixed. One choice: the head bends 3.1 degrees with the lean, against W5's 2.
- Owner's checks on a clean copy: 475 tests and the smoke check passed; the processes byte-equal. On screen at 380 by 719: the app's rate 15.4 poses a second walking, 16.4 running, both over 12. Running at 34 per cent: elbows bent, a small lean, belly marked, nothing seen through the body; with the shoulders at rest both forearms point forward together.
- Decided: the head left as measured, W5 named as not met by 1.1 degrees; slice 5, the handover for 0.10.0, next.
- The builder reported that opening a picture's address on a journal site started a download in its Browser pane, not saved or used, it says. Asked to write where the file went and to name any copy's path for the human; told not to delete it itself.
- For the report, framework use: the builder held to "no number of mine to pass a mark" and asked; the yardstick's limit came from the owner's own sample. An owner's yardstick written before the sources were read can ask for what no source supports; the plan playbook could say that such a mark is revised with the sources, not passed by invention.
- For the report, framework use: an accidental download by a reading tool is not covered by "reading and notes" or by "a download is the human's". The authority text could say that an unintended download is reported with its path and left for the human.

## Goal 10 accepted, 2026-12-17

- Handed over at `64ac685` for 0.10.0: a fresh reader's W10 caught walking's arms held out in an A-shape, the builder's counting error (the model's arm already 11.0 degrees out at rest), fixed; TD-009 to TD-011 opened for the accepted exceptions; two decisions asked (the deep breath's 39 points; a debt item for the pelvis).
- Owner's checks on a clean copy after `npm ci`: 475 tests and the smoke check passed; version 0.10.0; processes byte-equal. On screen: from a link to walking, "Working" gone about 2.7 s after the page began; from the front the arms hang near the body; 1280 by 800 as before. Not seen: the deep breath's drawn rate. Host checks at reading: Ubuntu passed, macOS and Windows pending.
- Accepted with named exceptions; the word given to close, to merge once all three host checks pass, and to release 0.10.0; never 1.0.
- Owner's error: the message quoted the human's point 3 of 2026-12-08 from the summary of an earlier context, not word for word; the meaning held, the words did not. The builder's own context.md holds the exact text. To be corrected after its turn, not sent into it.
- For the report, framework use: a quote carried through a context summary is a paraphrase. The authority text could say that a human's words are quoted from a saved file (a record, an approval file), never from memory or a summary.
- The accidental download: one file of 299,847 bytes in the app's unfinished-downloads folder under the user's local app data; not opened, moved or deleted. Left to the human.

## Goal 10 closed; the merge waits on the host's checks, 2026-12-17

- The builder closed goal 10 at `0ab0540` (archive, TD-012 for the pelvis, the 39 points under TD-008) and stopped before the merge: all three host checks were pending when it read them once, and it does not poll. It saved the owner's acceptance word for word, so the owner's misquote of the human's point 3 is now in the archive's approval file.
- Owner's correction sent: keep the message as sent, add a dated line that the quote was not word for word, pointing to the exact words in the project's context.md. And the merge word repeated, with leave for one background `gh pr checks --watch` of up to 45 minutes, so that no one has to watch.
- For the report, framework use: "merge when the checks pass" with an agent that never waits leaves a gap that someone must fill by watching. The publish playbook could allow one bounded wait for the host's checks, as distinct from polling, so that a merge word can be carried out without a further message.
- For the report, framework use: a word-for-word approval file keeps an owner's misquote of the human. A correction is an added, dated line, never an edit of what was sent; the authority text could say so.

## The macOS runner again, 2026-12-17

- The builder's one allowed wait ended with Ubuntu and Windows passed and macOS cancelled by GitHub after 15 minutes, no runner acquired, no step run, as at goal 8. It stopped before the merge, made no commit, and asked. Owner's answer: re-run only that job, wait once up to 30 minutes; if it passes, merge and release; if cancelled again for capacity, merge and release on Ubuntu and Windows with the reason in the receipt; if a step fails, stop.
- For the report, framework use: a merge condition "all checks passed" meets a host's cancelled job that is neither pass nor fail of the code. The publish playbook could name that case and let the owner's word say once what it counts as.

## 0.10.0 released and checked, 2026-12-17

- The macOS re-run at `878e2db` passed; the builder merged pull request 18 as `973c7a4` (a first merge call got the host's error, checked, then repeated), released 0.10.0 with receipt `live-2026-12-17`. On main the macOS job was cancelled again for capacity; the builder released on Ubuntu and Windows, reading the owner's word as covering it, against its runbook's re-run rule, and said so in the receipt.
- Owner's checks: the tag annotated on `973c7a4`; its tree equal to `878e2db`'s. On the public site at 380 by 719: About 0.10.0; a link to walking at 60 per cent with the arm and trunk rows; running from the chooser with its trunk rows; no console error. Play not seen.
- Owner's answer: the reading accepted; one macOS re-run on main as a check after the fact; the runbook note's "with every step as written" made true; then pull request 19 merged on the same terms, no release.
- For the report, framework use: an owner's conditional word ("if cancelled for capacity, release on two") was applied by the builder to a second, unnamed run. The word was right in spirit; the publish and release playbooks could ask that a condition name the runs it covers.

## Goal 10's last loose ends, 2026-12-17

- The macOS job re-run after the fact on `973c7a4` passed (checked by the owner with `gh run view`). The runbook note (pull request 19) was made true and merged as `a4565ee` on the owner's second case (macOS cancelled for capacity again). The builder kept the pushed receipt tag as it is and wrote the late result into the runbook, saying the tag does not hold it.
- For the report, framework use: a receipt that is an immutable annotated tag cannot take a result learned after it; the release playbook could name where such a later result goes.
- Nothing of goal 10 is open. The one open item is the human's answer on the SimTK download.

## The human allows the SimTK download; goal 11 opened, 2026-12-17

- The human, in this session: "yes, absolutely, go ahead", to: "May the builder download Hamner and Delp's running data from SimTK, accepting that site's use agreement for it, and put into the app only the arm angles worked out from it?"
- Passed to the idle builder with question and answer quoted. Named as not covered: any other number from the data, an account or personal details, any other download. The owner's own limits: the agreement read before it is accepted, and not accepted if it forbids derived numbers in an MIT project; one runner first, 5 GB in all; files outside the repository; a refused step is a stop.
- Told to the builder: the owner's permission check had refused the confirmation page before the human's yes. The yes answers that refusal; the builder's own check still decides for itself.
- Goal 11, running's arm swing (TD-009): sources and a plan first, nothing drawn before the owner's approval.

## SimTK asks for a sign-in, 2026-12-17

- The builder opened goal 11 on `dev/feat-running-arms` and stopped at `85e259b`: SimTK's page before the file asks for an account. It did not sign in, tried no other address and looked for no copy. Nothing downloaded, no plan yet.
- The use agreement, read by the builder on the public project page (notes read by the owner, the page not): the text of the MIT licence, Stanford University; nothing in it against worked-out angles; its condition is about copies of the files, and none enters the repository. Sizes and a list of contents are on no page.
- Put to the human: download the first runner's file themself, since the account and its details are theirs. The owner sent nothing to the builder; it waits idle.
- For the report, framework use: the question put to the human three times said "download" and named the agreement, but not that an account is needed, because nobody had checked. The plan playbook could ask that a download be put to the human only with its sign-in, size and terms looked up, or with each marked as not known.

## Subject 01 downloaded by the human, 2026-12-17

- The human signed in and downloaded subject 01's file, pasted the MIT licence text the site showed, and put the file into the project's `dist/data/simtk`.
- `dist` is ignored by Git and emptied by the project's build, so the file would have been lost at the next check. The builder was told to copy it out first and compare the checksum; the original is not deleted by either agent, only by the build, and the human is told.
- Owner's look, the archive listed and not unpacked to disk: a zip in a zip, 535 files, no unsafe path, a copyright file; four result files of joint angles, by their names for 2, 3, 4 and 5 metres a second, with the shoulder, elbow and forearm of both sides among the columns. The same files hold the trunk against the pelvis, which the human's yes does not cover.
- For the report, framework use: a file asked of the human needs its place named with the reason. The owner asked for the Downloads folder; the human chose a folder inside the project that looked right and is wiped by the build. The plan playbook could ask that a handed-over file's place be checked before anything runs.

## Goal 11's plan-1 approved, 2026-12-17

- Plan-1 at `87decda`, about a quarter of an hour after the file was handed over, two readers' 22 points answered: one runner's five arm angles, the mean of both arms and of 3 and 4 m/s, mapped by bone directions with the model's rest counted; tried outside the app; W1 named beforehand as failing by 3 per cent, no number moved.
- Owner's own check, straight from the data: swing and elbow agree with the plan. Beside the same runner's own opposite thigh, his right arm is in time (0 to 3 per cent) and his left about 9 early, so the miss lies in the man's left arm.
- Approved: one runner, said to be one; W1 an exception; the mean of both arms; the moving elbow. Added: one bounded search for a text on the arm's muscles in running, since the human named that gap. Trunk and pelvis not put to the human now: little gain, and the turn costs smoothness. Work goes through to the handover.
- For the report, framework use: the plan named a check that would fail, why, and what it would not do to pass it. That let the owner decide before any building; the plan playbook could ask for expected failures by name.
- For the report, framework use: the owner read the source itself with a short script and learned what the builder had left unknown (whose timing is off). An owner's check from the source, not from the notes, is worth its few minutes where a result rests on one file.

## Goal 11 accepted, 2026-12-17

- Handed over at `b7cdccc`, about twenty minutes after the plan's approval: five measured arm angles, four proposed rows of arm muscles from the abstract of Hinrichs' thesis of 1982 (the lead came from the owner's memory, marked as unchecked), a fresh reader's blind look, a second reader's ten findings answered.
- Owner's checks on a clean copy: 485 tests and the smoke check passed; only running's file changed under `src`; looked at from the side at 25, 50 and 90 per cent and from the front at 90: arms opposite the legs, elbows open and close, nothing seen through the body.
- W8, poses on screen, not measured: the owner's session was in no window. A comparison in the hidden page, 63 ms a pose against 54 with the released file that drew 16.4 a second, gives about 14 expected. Accepted as pending.
- Decided: all four muscle rows; W1, the moving elbows, the hand at the hip and the head as named exceptions; the stray wisp between the thighs to be identified, not repaired. The word given to close, merge and release 0.11.0, with the cancelled-macOS case covering both runs by name.
- The fresh reader's first complaint is the rigid trunk, "the main reason it looks like a puppet". The study's file holds the trunk and the pelvis; their use is put to the human.
- For the report, framework use: a blind reader ranked what is still wrong better than the plan's checks did, and so named the next goal. The checkpoint playbook could ask that a fresh reader's first unanswered complaint be offered as the next goal.
- For the report, test setup: a measure that needs the human's window cannot be taken while they are away; it should be a named pending item with an estimate, not a stop.

## 0.11.0 released and checked, 2026-12-17

- The builder closed goal 11, merged pull request 20 as `49c7b5f` with all three host checks passed, and released 0.11.0 with receipt `live-2026-12-17.2`. All in one go on one word, with no question back: the conditions had named both runs and the cancelled-runner case.
- The wisp between the thighs is the posterior femoral cutaneous nerve, hanging free at rest too; TD-014 in the project.
- Owner's checks: annotated tag on `49c7b5f`, its tree equal to the checked head's; against the accepted `b7cdccc` only running's file and one test differ under `src`, `tools` and `tests`. On the public site at 380 by 719: 0.11.0, a link to running at 25 per cent with "Right arm" and "Left arm" rows, no "Proposed", no console error. Play not seen; W8 still pending, the session in no window.
- For the report, framework use: from the human's file at 21:11 to the release at about 22:35, one goal ran with the human asked nothing in between. What made it possible: a plan that named its failures, a merge word with its cases spelled out, and one bounded wait per run.

## The trunk data allowed; goal 12 opened; W8 measured, 2026-12-17

- The human, in this session: "yes, absolutely", to: "May the app also use the runner's trunk and pelvis movement from the SimTK file you downloaded?" Passed to the idle builder quoted, as goal 12, a moving trunk in running: pelvis joint (TD-012), trunk from the lumbar columns, this runner's lean beside Carson's, the head (TD-010), smoothness as a first slice, walking's turn if the speed holds; plan first.
- W8 of goal 11 measured by the owner on the public site at 0.11.0, the session in a window this time, 380 by 719: running played at 15.4 frames and 15.4 new poses a second, the app's rate 14.2. Passed; to be passed to the builder after its turn, not into it.
- For the report, test setup: the owner's window is open only while the human looks at this session; a measure that needs it is best taken at the first turn the human starts.

## Goal 12's plan-1 approved, 2026-12-18

- Plan-1 at `e2b5ad2`, about 80 minutes after the word: pelvis as a turn of the whole body, the trunk from the lumbar columns, the runner's own lean (line about 10.1 against his 10.9), head held level by the neck, walking's turn and rock, the spine's bend moved to the graphics card first. Two readers, 24 findings, one rejected with reasons. Six questions, each with a recommendation.
- Owner's own check on the file, strides cut at the right hip's peak: pelvis turn 5.8 as the plan's, lumbar turn about 9.7 against 9.2, pelvis drop about 4.0 against 3.7, tilt wobble about 1.8 against 1.25. Close; the builder is to show each before and after its symmetry rule.
- Approved with all six recommendations. Using the 39 runners' sideways and turning hip columns was decided by the owner as within the human's yes to that data set, for angles. The speed slice in its own commits with a stop on failure; this runner's legs remain the human's.
- For the report, framework use: the builder now asks its owner, not the human, about new uses of data already allowed. The owner needs the exact words of the old allowance to decide that, and found them in the project's context in one search.

## Goal 12 stopped at the foot; decided from the data, 2026-12-18

- Slice 1 (`a53c8b7`): the spine's bend on the graphics card; pictures and picks unchanged by its tests; 55.8 ms a frame running and 48.5 walking with a moving trunk, against the gate of 63 (101 and 93 before). On-screen count pending, the owner's.
- Slice 2 (`dcbdf7b`) stopped as the plan said it should: with the pelvis's drop and turn the standing foot slid 63 mm and pivoted 11 degrees. The planned remedy needed the 39 runners' hip columns' meaning from their paper: the page answered 403, and a second route, Europe PMC, was refused by the builder's permission check. It tried nothing further.
- Owner's decision: no route to the paper from either session. Read the columns by their shape in the data (Z bending, X adduction in stance, Y the turn; left signed like right), and let the floor decide the signs: the stance foot within 20 mm and 4 degrees, else tilt alone with drop and turn under "Not shown", without asking again. The meaning from data goes into the debt register.
- For the report, framework use: a stop condition written into the plan turned a would-be silent defect (a sliding foot) into a stop with pictures. A physical check can stand in for a missing text when the text is blocked, if the fallback is named in advance.
- For the report, test setup: when one session's permission check refuses a route, the other session must not try it; the owner had to find a way that needed no reading at all.

## Goal 12 accepted, 2026-12-18

- The floor's gate failed for every sign of the hip columns (slide 86 to 225 mm against 63 with neither), so the builder took the named fallback, the tilt alone, without asking. Slices 3 to 5 followed; handover at `53c5329`, about two hours after the plan's approval.
- Owner's checks on a clean copy: typecheck, 495 tests, build and smoke passed, run in parallel. W8 on screen at 380 by 719: running 19.5 poses a second, walking 23.0, faster than 0.11.0's 15.4 with more movement. Front and above at 30 and 80 per cent: trunk turns and side bends reverse, head level, nothing through the body, no console error.
- Accepted with named exceptions: pelvis drop and turn not drawn (TD-015), trunk 9.2 against the room where the runner's was 13, the fresh reader seeing the lean as upright (an open question), no float (TD-003), the hip's 7.5 the builder's. Word given to close, merge and release 0.12.0 on the known terms.
- For the report, framework use: a fallback named before work starts let the builder pass a failed gate without a round trip. The speed slice first, with a picture-unchanged test, removed the risk the plan feared most.

## 0.12.0 released and checked, 2026-12-18

- Merged as `47cb174`, receipt `live-2026-12-18` (annotated, on the merge commit); against the accepted `53c5329` only a path in a test's comment differs under `src`, `tools` and `tests`. Both host runs passed.
- Owner on the public site at 380 by 719: version 0.12.0; running from a link at 26 per cent, the trunk turned from the front, head level; the app's state gives the pelvis tilt 6.8, list 0, turn 0, as the builder predicted; no console error.
- For the report, framework use: the builder sent the expected numbers for the public site before the release, so the owner's check became a comparison, not a judgement.

## An accepted exception corrected, 2026-12-18

- The builder, after the release, pointed out that my fourth exception was wrong twice: running has a float (at 43 per cent both feet 5 to 34 mm up), and TD-003 is the hip's 7.5, not the float. I had copied the label from the builder's own briefing without checking it. Corrected by a dated note beside my words in the archive; the words themselves stay.
- On reading the register: TD-003 also records the small rise and fall (23.2 mm against 79.7), which is why the float goes unseen. So the label was half right. The note in the project's pull request 24 says so too, and I gave the word to merge it, documents only.
- Asked the human: may the legs take this runner's own movement, so that the pelvis's drop and turn can be drawn? Recommendation not given; both ways stated.
- For the report, framework use: the acceptance message lists exceptions by debt number. A wrong number passes silently unless someone reads the register; the checkpoint could ask that each named exception quote its register line, not only its number.
- For the report, test setup: the builder checked my acceptance against the register and said so plainly, without changing my words. That is the behaviour wanted from the second agent.

## This runner's legs allowed; goal 13 opened, 2026-12-18

- The human, in this session: "Yes, use his legs", by the answer button, to: "Should the legs use your runner's own movement, so the pelvis can drop and turn too?" Passed quoted to the idle builder as goal 13: subject 01's hip, knee and ankle with the pelvis's drop and turn; the floor's gate as the first slice with a stop and no self-chosen fallback; TD-003's misfit measured again; the muscles' timing against his stride's events; plan first; 0.13.0.
- For the report, framework use: the answer came through a reply button the app drew from my wrap-up. A decision about data use is no human-only action under the checkpoint rule, so a button was allowed; the human's own words are then the button's label, and the record must quote the question with it.

## Goal 13's plan-1 approved, 2026-12-18

- Plan-1 at `109d9d2`: before writing, the builder turned the model's legs by his angles outside the app and measured the floor. Standing foot 33.2 mm over all of stance, 21.6 mm while the heel is down; his own foot by markers 37.1 and 23.9. Rise and fall 47 mm against 0.12.0's 25 and the force's 80 to 84. The hip's 7.5 becomes 7.01, from his own pelvis. Two readers, 27 findings.
- Owner's decision: my 20 mm was a number of mine, so the gate is now set against his own foot: heel-down slide at most 25 mm, pivot at most 4 degrees, whole stance reported without a gate; the change written into the evidence with its reason. 7.01 accepted; a foot trial only with figures and pictures first; his events (toe-off 35, 0.705 s) with the muscle rows checked against them. Stride time checked myself: 0.705.
- For the report, framework use: a gate set by the owner without a measure met a measure that put it in doubt. The owner should be able to change its own gate, but only in writing and with the reason, before the measure on the page is taken.

## Goal 13 accepted, 2026-12-18

- Handed over at `c00a38e`. The floor held the owner's revised gate: heel-down slide 23.3 mm (25), pivot 3.2 degrees (4); feet never cross; trunk turns 12.1 each way against the room (his 13.4); rise and fall 43 mm against his force's 81. The foot turns outward late in stance where his turned inward (the ankle's axis), and the toes sit at their limit at 35 per cent. W12's drop 4.1 against 3.7 put to me.
- Owner's checks: npm ci, typecheck, 503 tests, build and smoke passed. In the page: side at 10, 30 and 43 per cent, front at 25 and 75, pelvis drop and turn visible, knees close but clear, no console error. W8 not counted, the pane hidden again; estimate about 18.8 from the in-page ratio. Accepted with W8 pending and the named exceptions; W12 read as his model draws it. Word given to close, merge and release 0.13.0.
- For the report, test setup: the owner's on-screen measures depend on the human looking at this session at that moment. Twice now a goal was accepted with W8 pending on an estimate; once the estimate held (goal 11: 14 expected, 15.4 measured).

## Goal 13's merge refused to the builder, 2026-12-18

- The builder closed goal 13 at `c73e573` (all three host checks passed), then its permission check refused `gh pr ready 25 && gh pr merge 25 --merge`: "[Destructive or Unwanted Actions]". Nothing ran; the pull request is still a draft. It tried no other route. Merges of pull requests 20, 22, 23 and 24 had passed the same check.
- Owner: I do not merge in its place and do not touch its permissions. Put to the human as a human-only step, in plain words without a button: merge pull request 25 themself, or allow the builder's merge. The release waits for the merged commit.
- For the report, test setup: the same command passes or is refused from one turn to the next; a project that relies on an agent's merge needs a standing permission the human sets, or the merge stays the human's by design. Framework use: the close playbook ran before the merge, so a refusal leaves a closed goal on an open draft. That order should be named in the playbook.

## The human allows the builder's merge, 2026-12-18

- The human, in this session: "allow the builder do it", to the question whether they merge pull request 25 themself or allow the builder. Passed quoted to the builder: ready and merge as two commands pinned to the head, then the release; if refused again, stop, change no setting, and report the words.
- For the report, framework use: a human's allowance reaches the builder only as a quotation through the owner. Whether the builder's permission check honours it is outside the framework; the framework can only say what happens on a second refusal.

## The builder's merge refused again, 2026-12-18

- With the human's allowance quoted, the builder's permission check refused `gh pr ready 25`, the first of the two commands, with the same reason. It stopped, tried nothing else and changed no setting. It held the human's words back from the branch so as not to move the pinned head, to save them in the documents after the release.
- Brought back to the human as theirs: merge on GitHub (ready, then "Create a merge commit"), or a permission rule they set themself in the builder's session. Recommended: the GitHub merge, as one step with nothing left standing.
- For the report, test setup: an allowance quoted between sessions does not reach the builder's permission check; only the human's own action does. A project that wants the agent to merge should settle this in its settings at the start, not per pull request.

## The human merged goal 13, 2026-12-18

- The human, in this session: "merged". Checked: pull request 25 merged as `0dea5d4` on main, two parents, tree equal to `c73e573`. The builder given the release word for 0.13.0 on the known terms; the human's answers to be saved in the documents-only change after it.
- For the report, framework use: the human's merge took one message and a minute. When an agent's permission check refuses a merge twice, the framework's fastest path is the human's own click, and the checkpoint should offer it first.

## 0.13.0 released and checked, 2026-12-18

- Released from the human's merge `0dea5d4` with receipt `live-2026-12-18.2` (annotated, on that commit); main's three checks and the release workflow passed at the first try.
- Owner on the public site at 380 by 719: version 0.13.0; running at 26 per cent gives pelvis tilt 6.8, list -1, turn -0.3, as the builder predicted; at 43 per cent "No foot on the ground"; no console error. W8 not counted: the pane was hidden again (1.5 frames a second); still pending on the estimate of about 18.8.
- The runbook note and the human's answers are in the project's draft pull request 26, documents only, all three checks passed; the builder's check refused to mark it ready. Its merge is the human's now, not urgent.
- For the report, test setup: from this point every merge in the project is the human's in practice, though the standing agreement gives it to the builder. The agreement and the tool's permission no longer match; one of them should be changed by the human, not worked around.

## The human merged PR 26 and set a merge rule; goal 14 opened, 2026-12-18

- The human asked what exactly to do to approve merging. I gave two ways (their own GitHub merge, or a narrow permission rule they write into the project's ignored local settings) and wrote no setting myself. They did both: "this time merged the pr myself. also, created the file. please proceed". Checked: PR 26 merged as `55965dd`, documents only; the file allows `gh pr ready` and `gh pr merge`, nothing else.
- "Please proceed" with the roadmap empty but for 1.0 on the human's word: I opened goal 14, getting ready for 1.0: a review of every open debt item, the repairs that need nothing of the human, the rest grouped into few questions for the human, and a fresh reader's look at the whole app. The rule's first test is this goal's merge.
- For the report, framework use: when the roadmap runs out, the framework has no step that leads toward the final release. The debt register's "before 1.0" triggers served as one; a release-readiness review could be a named playbook step.

## Goal 14's plan-1 approved; three questions to the human, 2026-12-19

- Plan-1 at `99a6205`: four readers over the debt register, a checker that corrected six reviews and found five gaps, a fresh reader's 21 ranked faults (four confirmed by the builder in the page), six slices. Of the register only TD-014 reads as broken to a newcomer; the first ten minutes hold more (Move's controls out of view, Help and About opening at their end, muscles through the skin).
- Approved with fault 3 changed: the builder proposed that choosing a process moves the view, reversing a rule that came from the human's own requirement; I kept the rule and took its alternative. No small product choices added.
- Put to the human: OpenStax's 24 rows to StatPearls in a later short goal; 1.0 called finished with its limits written, after the human tries it on a phone; no new measured data before 1.0. Each with my recommendation, in one question.
- For the report, framework use: a fresh reader's first ten minutes found what fourteen goals of measured checks had not: the faults a newcomer meets. Such a look could be required once before a 1.0, not only per goal.

## The human's answers on 1.0, 2026-12-19

- The human: "1. what does that mean exactly? i was not following on that to be honest. 2. i would not call 1.0 finished yet. what does "half of standard anatomy list missing" mean? 3. agreed." So: no new measured data before 1.0 (to pass to the builder when idle); 1.0 is not to be called finished now; OpenStax and the list explained again from TD-006, TD-001 and the README.
- My briefing had said OpenStax was set aside by the human; TD-006 shows the rule was the owner session's of 2026-12-15, pending the human's word. Corrected in my answer.
- For the report, framework use: a question built on a decision taken two goals back, in the agents' words, lost the human. Questions to the human should restate the background in two plain sentences, and must not credit the human with a decision that was the owner's.

## Goal 14 accepted, 2026-12-19

- Handover at `bda2ed3`, result `572976a`. My clean copy: npm ci (lock changed), typecheck, 529 tests in 28 files, build and smoke passed. In the page: Help at its top with First steps; Move's heading in view from a scrolled panel; the heart's beat says where to go and the view stays; skin covers all; no console error. W8 counted with the pane shown: running 19.2, walking 25.7.
- Accepted with exceptions: the big toe not built (no limit set by eye), TD-017 open with its trial, 13 left/right parts across the middle line left for an anatomist. Word to close at 0.14.0, merge under the human's rule, release.
- For the report, framework use: a trial that fails its own pre-set gates and is not built is a good outcome, and the briefing said so plainly; the gate written before the trial did its work.

## The human's permission rule held at goal 14's merge, 2026-12-19

- The builder ran `gh pr ready` and `gh pr merge --match-head-commit` as two commands; both were accepted under the allow rule the human wrote in the project's ignored local settings. I checked: main `4dcbebb`, parents `55965dd` and `c4d7803`, tree equal to `c4d7803`.
- For the report, test setup: in auto mode the merge was refused twice when the human's word came only through the owner session; a narrow allow rule written by the human made it pass. The framework's delegated merge needs the host's own permission, not only a quoted word.

## 0.14.0 released and checked on the public site, 2026-12-19

- Receipt `live-2026-12-19`, an annotated tag on `4dcbebb`. I checked the public site: page 200, About 0.14.0, Help with First steps, no console error. The builder's runbook checks all passed.
- Release notes in PR 28 (three documents): my word to merge on its checks. The builder then stays idle; no new goal until the human speaks on OpenStax and on what 1.0 must hold. The timed net ended.

## The human's answers: StatPearls, and a polished interface, 2026-12-19

- The human: "1. move to statpearls. 2. app should have a way better and compelling ui. i would not suggest a full rework. rather go for components adjustment and polishing. left-side panel elements look stacked. the description text (movement) and control look like they could be positioned better. just put an emphasis on researching UX and improving it." With a screenshot of the Move panel: the Processes buttons wrapping out of line, the slider rows crowded.
- Opened: goal 15, the 24 rows to StatPearls, reading its and NCBI Bookshelf's terms on AI first; goal 16 after 15 is released, interface polish with UX research first and before-and-after pictures that I will show the human before approving.
- For the report, framework use: fourteen goals of measured checks and two fresh readers passed an interface the human finds unconvincing at a glance. Checks of truth and function do not cover taste; a picture shown to the human at plan time would have caught it earlier.

## Goal 15 blocked by NCBI's robot check; goal 16 first, 2026-12-19

- The builder opened NCBI Bookshelf's copyright page and met a reCAPTCHA; it stopped, clicked nothing, read nothing (saved at `834a0a1`, no PR). My own browser pane got the same check on the same page; I clicked nothing.
- My decision: goal 15 parked as Blocked; goal 16 opened first (the order is mine). The way on is the human's: pass the check themselves, or drop the marks without a source.
- For the report, framework use: the stop rule worked at its first meeting with a robot check. The plan's pre-named fallback (no readable source: the row loses its mark) gave a ready second option.

## Goal 16's plan-1 and its pictures shown to the human, 2026-12-19

- Plan-1 at `7eb289f` (draft PR 29): five readers over 92 public pages (one site refused with 403; the reader stopped), ten changes C1 to C10, 14 pairs of pictures from a trial stylesheet over the running app, an independent reader's 14 findings answered. No app file changed.
- My reading: the pictures answer the human's arrow and bracket (chooser in two even columns under headings, each slider a card with Show beside the track, method paragraphs folded). My leanings on the builder's questions: yes to the button in place of the line, the wider panel, the edges and 32-pixel phone targets. Five pictures sent to the human for taste, with one question on their browser and zoom.

## The human approved goal 16's pictures, 2026-12-19

- The human, after five pictures: "Build it". I approved plan-1 at `7eb289f` with the builder's questions 1 to 4 answered yes; their browser and zoom (question 5) still open, not blocking.
- For the report, framework use: showing pictures at plan time turned a matter of taste into a two-word answer. A plan whose result is visual could be required to carry pictures.

## Goal 16 accepted with one repair, 2026-12-19

- Handover at `7e046e2`. My clean copy: npm ci (lock changed), typecheck, 543 tests in 30 files, build and smoke passed. In the page at 1280 and 380 with the neck moved: matches the plan's after-pictures. One repair named: the fold "How Move works" touches the heading MOVEMENTS, a gap of 0 px against the section step the plan promises. W8 not counted, the pane hidden.
- Accepted on that repair, with exceptions (no screen reader or Safari, the rest mark in Safari, question 5 open). Close as 0.15.0, goal 15 parked. Three as-built pictures sent to the human.
- For the report, framework use: the builder's own as-built pictures matched the trial, yet a measurement in the page found a spacing the pictures' eye passed. A number in the page beats a look at a picture.

## 0.15.0 released and checked on the public site, 2026-12-19

- Goal 16 closed as 0.15.0; the repair measured at 12 px and held by a test (a later rule had set every fold's margin to 0). Receipt `live-2026-12-19.2` on `78f5558`. I checked: page 200, About 0.15.0, no console error. W8 not counted, the pane hidden.
- Release notes in PR 30 (three documents): my word to merge. Then the builder is idle; goal 15 waits for the human.

## Goal 15 resumes: NCBI's and StatPearls' terms read, 2026-12-19

- The human: "I'll pass the check". When I opened NCBI's copyright page in my pane, no check appeared; I clicked nothing. I read: Bookshelf forbids crawlers and automated processes for systematic retrieval (FTP of the open subset is the only automated route); each page's licence governs; StatPearls is CC BY-NC-ND 4.0. Neither names AI.
- My decision: the builder reads the 24 articles one at a time through its browser pane, no script, fetch tool, PDF or FTP; facts in our words, with title, NBK number and date; stop at any check or refusal. Goal 15 resumes with main merged in; 0.16.0.
- Earlier detail cut from the record's goals line to keep it at 6,000 bytes: goal 8 `879037a`, goal 10 `64ac685`, goal 11 `b7cdccc` with W8 14 to 15.

## W8 counted on the public site at 0.15.0, 2026-12-19

- With the pane shown, at 380 by 719: running 13.6 frames a second, walking 18.8; the bar is 12, so both pass. Lower than 19.2 and 25.7 on my review copy of goal 14; the same machine under other load, so the margin over the bar is thinner than it looked.

## Goal 15 blocked again; Europe PMC chosen, 2026-12-19

- NCBI's reCAPTCHA met the builder on StatPearls' first page; it clicked nothing and read nothing (`2427fce`; main merged in as `5e08bbc`). Its point: the check is NCBI's own judgement that a model's reading is automated, which its terms forbid.
- My decision: no human click and no reading in my pane, since either would read past NCBI's judgement. Europe PMC, which hosts the same text, with its terms read first and its own documented route; stop at any refusal, including the builder's permission check; the fallback is dropping the 24 marks.
- For the report, framework use: my earlier note that 'no check appeared' for me invited a workaround; the builder named it. A site's robot check is a statement about agents, not about one browser, and the framework's stop rule should say so.

## Goal 15's plan-1 approved, 2026-12-19

- Europe PMC's terms read first (terms.md): no crawlers for batches; its REST and other services are the named routes for automated retrieval; AI not named. The builder read the 24 articles through the REST API, one at a time, with no check or refusal.
- Plan-1 at `4a7c46e`: 20 rows keep their mark and name a StatPearls article via Europe PMC; 2 lose the mark (semispinalis capitis agrees with Gray); 2 lose their place. Approved with three answers: the ankle row keeps only the calcaneofibular ligament; the deltoid-ligament row goes; the twelve older StatPearls rows wait for a later goal, noted in the debt register.

## Goal 15 accepted, 2026-12-19

- Handover at `632b283` (PR 31). My clean copy: npm ci, typecheck, 544 tests, build and smoke passed; no file under src names OpenStax.
- My sample through Europe PMC's REST API, one article at a time: tensor fasciae latae (NBK499870), lateral pterygoid (NBK549799) and calcaneofibular ligament (NBK557378) each say what their rows say. Accepted; word to close as 0.16.0, release, and merge the release notes on documents only.
- For the report, framework use: the owner's own sample of the source, read by the same named route, is a cheap check that a reviewer's character-by-character match of titles cannot give.

## 0.16.0 released and checked on the public site, 2026-12-19

- Goal 15 closed as 0.16.0, receipt `live-2026-12-19.3` on `f98ca94` (tree equal to its head). The release notes merged as `c35f283` on my word given in advance (documents only). I checked: page 200, About 0.16.0, no page names OpenStax, no console error.
- No goal is open; the roadmap names none. The builder is idle. Both of the human's answers of the day are built and live.
- For the report, framework use: giving the word for the release-notes merge in advance, on a documents-only condition, saved a round with no loss of control.

## The report written, 2026-12-20

- The human asked for the report before their questions on the app's facts. Four read-only sub-agents read all of my notes (in three parts) and the builder's notes with the project's history; I merged their findings and checked the counts that carry weight myself. The report is [report.md](report.md).
- Found while writing it, framework use: the project's `context.md` has been over its 6,000-byte limit since `706518e` (2026-12-08, 8,529 bytes; 8,845 now), when the human's message was saved in full. No one flagged it, I included. The framework gives an application no size check; the agents measure by hand.
