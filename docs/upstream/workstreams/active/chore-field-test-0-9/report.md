# Field test of Progress-Driven SDLC 0.9.0: report

Date: 2026-12-20.
Framework tested: version 0.9.0. Its text was not edited during the test; the last change to `AGENTS.md` and `docs/framework/` is `b3ccad6` of 2026-11-30, made before the test began.
Project: open-human-body, an open-source 3D model of the human body in the browser, MIT licence. Its main branch was at `c35f283` when this report was written.
Written by: the tester session, which was also the project's owner. The [research brief](research-brief.md) gives the setup and the rules.

## 1. The answer in short

The research question was: does a document-based framework for one human and one coding agent hold up over the whole life of a real project? Where does it block, slow or mislead the work?

Answer: yes, it held up, with the qualifications below.
- A human who is not a programmer, one builder agent and one owner agent took a real product from an empty repository to sixteen public releases in twenty days.
- The human wrote few messages, mostly decisions and a few looks at the product.
- The framework's skeleton held under heavy strain: sixteen usage stops, many context compactions and a four-day authority standstill. That skeleton is the record kept first, honest result words, work in long stretches, a fixed release order with a receipt, and the human's reserved decisions.
- Nothing kept in the records was lost.

Where it was weak, in order of weight:

1. **Acceptance.** Building was rarely the problem; knowing that a result was right was. Several times the builder's tests, its reviewers and the owner all passed a result that the human then saw was wrong at a glance:
   - a "complete" body with no face muscles;
   - running that moved only the legs;
   - an interface that did not convince.

   In each case the yardstick shared the builder's blind spot.
2. **Authority carried by an agent.** The framework's rules on permission are strict and right in principle. But they name no way out when a host's permission check refuses a step, or when the human's word reaches the acting agent only as a quotation. That cost four days of standstill on 2026-12-04 to 12-08, and two merges the human had to do by hand on 2026-12-18.
3. **Missing words for real states.** Reality produced results the status words cannot name:
   - a check the host cancelled;
   - a failed mark accepted as an exception;
   - a measure that could not be taken here;
   - evidence withdrawn because its tool was wrong.

   The agents invented wording each time.
4. **Size and reading cost.** The 6,000-byte limits kept the records lean. They also squeezed out detail and the human's own words. The project's `context.md` has been over its limit since 2026-12-08, and no one flagged it. Reading "only when triggered" did not hold at the start.

Most of the friction, by time lost, came from the test setup rather than the framework:
- three roles in two agent sessions;
- one shared usage allowance;
- a browser pane that is often hidden;
- notices between sessions that did not arrive.

Section 5 keeps these apart.

## 2. What was done

- Duration: 2026-11-30 to 2026-12-19, twenty days.
- Roles:
  - The human is the final authority.
  - The owner session (this one) controlled and accepted the work and tested the framework.
  - The builder session, one long session for the whole test, planned and built.
- Goals: sixteen accepted. In the order built: 1 to 6, then 9, 7, 8, 10, 11, 12, 13, 14, 16 and 15.
- Releases: sixteen, from 0.1.0 (`live-2026-12-01`) to 0.16.0 (`live-2026-12-19.3`), each with an annotated receipt tag. The human has not called 1.0 and said on 2026-12-19 that it is not finished yet.
- Pull requests: 32, all merged. Seventeen carried goals and fifteen carried documents only. The human merged two by hand (25 and 26). The host shows every merge under one account, so only the records tell who merged.
- Commits on main: 361, of which 322 are not merges.
- Tests: 62 at 0.1.0, 544 in 30 files at 0.16.0. All passed at each release, with a smoke test of the built site.
- Debt register: 19 items, 13 open and 6 resolved.
- Usage stops: 16 by 2026-12-16. The weekly limit of 2026-12-10 alone stopped both sessions for five days, a quarter of the test.
- Pace: the goals got faster.
  - Goals 1 to 5 took one to two days each.
  - Goals 6 to 9 were stretched by the authority standstill and the weekly limit.
  - Goals 10 to 16 brought seven releases in three days (2026-12-17 to 12-19). Goal 11 took about 84 minutes from the human's data file to the public release, with no question to the human.
- Evidence kept:
  - the tester's [field notes](field-notes.md): 123 sections, about 205 KB;
  - the human's words behind each decision in [decisions.md](decisions.md);
  - the builder's own field notes in the project (`docs/field-notes.md`, 112 notes, 100,770 bytes);
  - the project's sixteen archived workstreams, each with its plan, evidence and approval;
  - the release receipts.

## 3. How this report was made, and its limits

Four read-only sub-agents read all of the evidence:
- one each for the three parts of the tester's notes;
- one for the builder's notes and the project's history.

Each returned findings with dates, commits and the framework file concerned. I merged their findings and checked the counts that carry weight myself: commits, tags, the size of `context.md` and the framework's history. I checked nothing else again.

Limits:
- One project, one human, one tool (the Claude desktop app) and one model family. The builder's model was switched once, on 2026-12-16, because of a weekly limit.
- The observers took part. The owner session wrote the tester's notes, and it also accepted the work and made some of the mistakes reported here. The builder wrote its own notes.
- The number of the human's messages was not counted. The builder's note 44 counts about five human messages for the first two goals.
- No control group: nothing shows what the same project would have cost without the framework.
- The test of a fresh session taking over the work was not run. It waits for the human's word.
- The findings are the agents' observations. The human has confirmed only the decisions quoted in [decisions.md](decisions.md).

## 4. Findings on the use of the framework

Each finding gives:
- what happened, with its date and evidence;
- the framework file it concerns;
- the change it suggests.

The proposal in section 7 gathers the changes.

### 4.1 Acceptance and evidence

**A1. Criteria taken from the builder's own view passed wrong results.** The pattern held through the test:
- Goal 2, "Complete body", was accepted on criteria drawn from the builder's own list of gaps. Two reviews and the owner passed it, and it was released as 0.2.0 (2026-12-01). The human then saw a face with no muscles (decisions.md, 2026-12-01).
- Running and walking were accepted against a yardstick from a paper about legs, which "can only find leg gaps". The human found on the public site that the arms did not even swing (2026-12-16).
- A rule of the builder's own reading made the "missing" count fall from 832 to 785. A stricter reading of the same yardstick raised it to 1,407.
- A fit figure of 1.5 mm was the very quantity the builder's method minimised. A review then found a tenth of the nerve points inside bone.

Files: plan.md, evidence.md, close.md.
Change:
- A goal that claims a whole names an outside reference.
- The accepting side writes its own sample before it sees the evidence.
- The plan asks what a person would expect to see that the source does not cover.
- A number the method itself optimises is not evidence.

**A2. Looking is evidence of its own kind.** Looks found faults that tests and readers of text missed:
- parts floating free (17 of them, 2026-12-02);
- an arm dragging thigh parts;
- nails under the skin;
- a flicker missed by four sceptic and four checker sub-agents (2026-12-09);
- the heart drawn red on red (2026-12-16);
- a gap of 0 px between a fold and a heading, which the builder's own after-pictures passed. The owner measured it in the page (goal 16, `7e046e2`).

The window also matters:
- The owner checked at 1,280 by 800; the human used a 380-pixel pane. There the collarbone moved 2 px and looked frozen (2026-12-03).
- Checks gave no numbers while the browser pane was hidden.

Files: build.md, evidence.md, plan.md.
Change:
- A result that moves or is seen gets at least one criterion settled by a look, with who looks.
- A thing that moves is checked by watching it move.
- The handover names the window sizes tried, and the human's size is one of them.

**A3. Each layer of checking caught a different kind of fault; none was enough alone.** The notes credit none of the faults below to the test suite. The suite grew from 62 to 544 tests and held each repair afterwards.
- The builder's reviewer sub-agents found:
  - 11 interface defects at goal 1;
  - "Rest" leaving the trunk bent;
  - the colon moving with the jaw;
  - swapped thumb-flexor files;
  - sentences written from memory although the notes held the texts;
  - a sign error.
- Fresh readers and trial agents, who knew nothing of the work, found:
  - a movement drawn 35 cm through the floor (2026-12-04);
  - walking arms held out in an A-shape;
  - the rigid trunk ("the main reason it looks like a puppet"), which became goal 12;
  - 21 newcomer faults that fourteen goals had missed (goal 14, 2026-12-19).
- The owner's own samples and looks found:
  - about 12 of 209 audit pairs wrongly marked present;
  - the flicker and the red-on-red heart;
  - the 0 px gap;
  - the cause of a failed check, in the runner's left arm;
  - a builder plan that reversed a rule from the human.
- The builder caught the owner too:
  - a false sentence to the human ("OpenStax never named in the app": 24 released rows named it, 2026-12-15);
  - a wrong exception label (TD-003, 2026-12-18);
  - a note that invited a way around a robot check (2026-12-19).
- The human's eyes found:
  - the face (12-01);
  - the collarbone (12-03);
  - that the view moving by itself was disturbing (12-04);
  - the legs-only running (12-16);
  - the interface as a whole (12-19: "app should have a way better and compelling ui").

Files: collaboration.md, close.md.
Change:
- Say that acceptance is layered, and that each layer finds what the others cannot.
- One review by a fresh reader is required before a release that is meant as complete, and before 1.0.

**A4. Taste is not measured; pictures settle it.** Fourteen goals of measured checks did not make the interface convincing. Goal 16's plan carried 14 before-and-after picture pairs. Five were shown, and the human answered "Build it".
File: plan.md.
Change: a plan with a visible result carries pictures of it.

**A5. The status words lack cases that kept happening.** The agents had to invent wording for:
- A check the host cancelled, neither passed nor failed. macOS runs were cancelled more than five times, with waits of one to two hours (statuses.md).
- A mark that failed and was accepted as a named exception. Examples: P5 by 1 point of 3,392; the deep breath at 36 points against 7; the ribs missing the breastbone by 10.2 to 12.9 mm; W5, the head bending 3.1° against 2°.
- Evidence withdrawn because the measuring tool proved wrong.
- A measure that cannot be taken in this environment. W8 needs the pane on the human's screen.
- A check that needs a specialist no one here has: "not checkable by this team".
- An assumption tested that did not hold. Its report was the most useful part of the goal-7 report.

Files: statuses.md, evidence.md.
Change: add the host-cancelled result and "Failed, accepted as an exception", recording who accepted it and when. Say how evidence is withdrawn. Say that a criterion's result may be "not measurable here", with the reason and who can measure it.

**A6. A criterion needs its instrument and its fail value.** Three criteria measured nothing:
- "Floor within 2 cm" could not fail: the app lifts the body until a foot stands.
- "Is measured" is met by any number.
- The owner's foot-slide gate of 20 mm was set before any measure. The model measured 21.6 mm and the runner's own foot 23.9 mm.

Two practices worked:
- Plans that named the check expected to fail (goal 11, `87decda`).
- A trial before code that stopped with numbers:
  - the deep-breath trial stopped false hope at 90 torn muscle parts;
  - the floor gate failed for every reading of the hip columns, and the builder took the named fallback without asking.

File: plan.md.
Change:
- Each criterion names the instrument that reads it and how it would fail.
- Expected failures are named in the plan.
- Where a criterion may fail on the material, measure first without changing the product.
- A gate may be revised before its measure, only in writing with the reason.

**A7. Sources: two agents remembering the same thing are not a source.**
- The owner nearly misstated a textbook's licence from memory (2026-12-02).
- Readers twice found sentences written from memory (`6e429ad`, `7cac735`).
- A notice against taking a book into language models was found only because the builder read the page itself, not a sub-agent's summary (2026-12-15).

Files: evidence.md, build.md.
Change:
- Agreement among agents is not a source.
- Each sentence of a content file traces to a note, or says it was set by the builder.
- A fact read only by a sub-agent is marked as such.

**A8. Exceptions named by number alone go wrong.** At goal 12 the owner listed "no float (TD-003)", copied from the builder's briefing. Running has a float; TD-003 is something else. It was corrected by a dated note and project pull request 24.
File: checkpoint.md.
Change: a named exception quotes its line in the register.

### 4.2 Authority

**B1. A relayed agreement meets "the human's own message".** authority.md lets the task and the agreement arrive through another session. It also requires a human-only action to rest on the human's own message in the acting session. With a relay, the two rules collide.
- On 2026-11-30 the builder took the stricter reading and held the first acceptance overnight for one human message (builder's note 1).
- Later, merges and releases passed on the owner's quoted word, under the human's standing message of 2026-12-08, which the human sent in the builder's session.

File: authority.md.
Change: say which sentence wins. For example: a relayed agreement takes effect once the human confirms it in the acting session.

**B2. A host's refusal has no named way out.**
- On 2026-12-04 the builder's permission check refused the merge of pull request 12 and the download of a data set. Merges 9 to 11 had passed.
- The owner passed on the human's allowance, and the check refused again (`0b37aea`). Its text invited "other tools"; the builder declined.
- Both agents found the right conduct from their own judgement, not from the framework: stop, try no other route, and leave the refused step to the human.
- The standstill lasted four days. It ended on 2026-12-08 within about 40 minutes, when the human sent a prompt the owner had drafted in the builder's session. The receipt records: "Four days of standstill came from a channel and not from a decision."
- It recurred on 2026-12-18:
  - the merge of pull request 25 was refused twice, the second time with the human's allowance quoted;
  - marking pull request 26 ready was refused.

  The human merged both. Then the human wrote a narrow allow rule in the project's local settings, and it held from goal 14 on.
- Conclusion in the notes: a delegated merge needs the host's own permission, settled at the start, not a quoted word.

Files: authority.md, close.md, release.md, checkpoint.md.
Change:
- One sentence: a refusal by a host control is the human's to lift in that session. No other agent or session does the refused step.
- Name the ways out, and let no agent pick among them:
  - the human acts at the host (merges or releases themself);
  - the human sends a message in the acting session, drafted by the agent. The draft says who wrote it and points out anything in it that widens a permission;
  - the human writes a narrow permission rule.
- The first offer after a refusal is the human's own click.
- Settle the host permission for routine merges when the agreement is made.

**B3. A robot check is a statement about agents, not about one browser.** On 2026-12-19 NCBI showed reCAPTCHA to the builder (`834a0a1`).
- The owner's pane happened to load without one, and the owner noted that. The note invited a workaround.
- The builder met the check again (`2427fce`). It pointed out that the check is the site's judgement that a model's reading is automated.
- The owner ruled out both a human click and reading in its own pane, and chose Europe PMC, whose terms name its REST interface for this use. That worked.

File: AGENTS.md (host controls), authority.md.
Change: name bot checks next to host refusals. Use a documented automated route, or drop the claim.

**B4. The edges of reserved words are unclear.** These cases had no rule:
- Is fetching a page a download? Ruled by the owner on 2026-12-04: reading is reading, keep no copy. Settled by the human on 2026-12-17, who allowed web reading and notes.
- Is a source's licence the human's decision, when the human keeps only the product's licence? (2026-12-01, 2026-12-17.)
- Does a human's precedent reach a like case? Wilson 2001 led to a CC BY-NC source on 2026-12-17.
- A download question named the terms but not that the site needs an account. The builder stopped at the sign-in (2026-12-17).

The owner decided the first three for the human and told them, so they could stop it. Earlier goals had read Gray and others on the owner's word alone: a reach of what the human keeps that was never put to them.

File: authority.md.
Change:
- Say whether reading for sources is a download.
- Say whether source licensing is a material decision.
- A precedent reaches a like case only when the human says so.
- A download question names its sign-in, size and terms, or marks each "not known".

**B5. Quote the human only from a saved file.**
- On 2026-12-17 the owner quoted the human's point 3 of 2026-12-08 from a context summary. The meaning held and the words did not.
- The builder saved the quote word for word in an approval file.
- It was corrected by an added, dated line pointing to the exact words.

Files: authority.md, close.md.
Change: quote the human only from a saved file. A correction is an added, dated line, never an edit of what was sent.

**B6. What worked in authority:**
- "A stricter recorded choice always wins" settled the OpenStax notice and the data gap at R7. In the R7 gap, stored data went wider than the human's "only worked-out angles" and was found six days late.
- Acceptance, merge and release as three separate words in one message, each with its conditions, needed no follow-up question.
- The owner answered reversible decisions inside the product itself and told the human in a few lines. This kept the human's questions few.
- The publish playbook's check of commit metadata before the first push caught a personal e-mail address. A no-reply identity was used instead.

### 4.3 Records and reading

**C1. Record first held through every interruption.** Nothing held in the records was lost through:
- sixteen usage stops;
- many compactions of both sessions;
- one five-day stop;
- restarts from the record alone.

What went stale was text inside the records. Twice the builder's record said "package 1" when packages 1 to 3 were done. After a compaction the builder read the record 24 tool calls late (note 48). A save cut in the middle left lines from two moments. "Save after each part, the record first" carried the builder through three stops on 2026-12-16. On 2026-12-10 the builder was cut with 17 files unsaved.
Files: build.md, AGENTS.md.
Change:
- The commit that finishes a package ticks it and rewrites the next action.
- Save before any stretch of sub-agent checks.
- After a compaction, read the record before acting.

**C2. The 6,000-byte limits cost detail and the human's words.**
- The project's context reached 5,992 of 6,000 bytes. 2,300 of them were quoted agreements, so each new fact pushed an old one out (notes 5, 20, 26, 33).
- On 2026-12-08 the human's message was saved in full (`706518e`), and context rose to 8,529 bytes. It is 8,845 bytes now. That is over its limit in documents.md, and no one flagged it, the owner included.
- The tester's own record was cut down several times to stay at or under 6,000 bytes. Its decision words moved to [decisions.md](decisions.md) on 2026-12-01, which worked well.
- No home exists for:
  - developer documents (the builder chose `docs/dev/`);
  - an inventory of downloads (`docs/data-sources.md`);
  - open review findings;
  - reading notes.

File: documents.md.
Change:
- The human's quoted words live in a file of their own outside the limit. Context and the record link to it.
- Name homes for developer documents and source notes.
- Give applications a size check of the record and context, or have the agent measure both at each checkpoint. Today the framework gives an application none.

**C3. The handover section earned its place.** On 2026-12-01 the reset record grew a section "For the session that takes the next goal". close.md does not ask for it. It later served its own author after a restart (note 47).
File: close.md.
Change: name the section.

**C4. Reading "only when triggered" did not hold at the start.**
- The tester's first session read almost the whole framework at once: 52,710 bytes.
- The builder's first session read 15 files, about 55 KB. Its note 14: the triggers saved nothing in a first full life cycle.
- Later, on 2026-12-15, every part of the plan playbook was applied "after fifteen days in one session with many compactions", without a reminder.

File: AGENTS.md.
Change: accept that a first session reads widely. Keep the routine reading small, and measure that instead.

**C5. One long session works.** The builder ran one session for the whole twenty days. The owner did too, with compactions. The framework's aim of long sessions held. The fresh-session test is still pending.

### 4.4 Flow, publishing and release

**D1. The release order held every time.** Close, merge, release and receipt took about three to three and a half minutes. The receipts grew lines that proved their worth:
- "Known after the release": a released About sentence was untrue on 2026-12-02;
- "What did not come out as planned": the four-day standstill shown to anyone who reads only the release;
- "Known to be poor";
- "Not verified by anyone".

On two releases the builder sent the numbers the public site should show, so the owner's check was a comparison, not a judgement.
File: release.md.
Change:
- Add these lines to the receipt's list.
- Name where a result learned after an immutable receipt goes. A macOS run passed after 0.10.0 was released; its result went into the runbook.

**D2. Waiting for the host's checks.**
- The builder read the checks once, found them pending and stopped; it does not poll.
- A cancelled run fitted no rule.
- A condition the owner set for one run was applied to a second run it did not name. 0.10.0 was released on Ubuntu and Windows only. The builder disclosed it, and the owner accepted it after the fact.
- From goal 11 on, merge words named every case, and goal 11 ran from plan to release "in one go on one word, with no question back".
- During a host outage the release waited about a day, while the next goal started from the closed, unmerged commit.

File: publish.md.
Change:
- Allow one bounded wait for the host's checks, as distinct from polling.
- A merge condition names the runs it covers.
- Say what may proceed while the host is down.

**D3. The order of close and merge.** Goal 13 was closed (`c73e573`), and then its merge was refused. That left a closed goal on an open draft.
File: close.md.
Change: name the order, and what holds when the merge is refused after the close.

**D4. Documents after a release.**
- A separate branch, pull request and merge word for four to six lines of post-release documents collided with the next goal, and was dropped by 2026-12-02.
- The owner's advance word to merge a documents-only change saved a round and lost no control.

Files: release.md, publish.md.
Change: post-release documents travel on the next goal's branch, or merge on an advance word limited to documents.

**D5. No step leads to the final release.** When the roadmap ran out (2026-12-18), the debt register's "before 1.0" triggers served instead. Goal 14 was opened as a readiness review. Its fresh reader found what fourteen goals had missed.
Files: close.md, release.md.
Change: name a readiness review before 1.0, with a fresh reader.

**D6. Smaller gaps in the flow.** None of these has a rule yet:
- a goal cut short after it was built (walking released alone, running split off);
- work that stands on unmerged work (two accepted goals waited behind one question on 2026-12-16);
- a plan approved in slices;
- an accepted exception that is also debt;
- sub-agent worktrees left behind, whose removal is a deletion reserved to the human;
- a file the human handed over, placed where the build deletes it (2026-12-17).

Files: plan.md, close.md, documents.md.
Change: a sentence each.

**D7. The plan form worked.** Two kinds of plans were answered in minutes:
- plans that put closed questions, each with a recommendation;
- plans that named their measure before promising, a list of what was refused, and a stop condition ("stop if the check refuses").

Even so, a plan was once ordered to wait "after the release" and lay as a draft in a temporary folder until it was moved onto its own branch (2026-12-04).
File: plan.md, build.md.
Change: push early in planning too, not only while implementing.

### 4.5 Communication with the human

**E1. The briefing form carried well.** One paragraph, separate decisions, alternatives, a recommendation, a way to try, the source and "Status now". It also served between the two agents. Honest "not as it should be" lists turned complaints into one-sentence decisions.

**E2. Questions lost the human when the background was in the agents' words.**
- On 2026-12-19 the questions on 1.0 rested on a decision taken two goals back. The human answered: "what does that mean exactly? i was not following".
- The same briefing credited the human with setting OpenStax aside. It was the owner's decision of 2026-12-15 (TD-006).
- On 2026-12-08 a long briefing put the wanted step in the middle. Its buttons pointed to two ways the human had already refused, and the human repeated "please tell the builder yourself". A three-sentence answer then worked.

File: checkpoint.md.
Change:
- Restate the background in two plain sentences.
- Say whether each statement was observed or inferred from a rule.
- Never credit the human with an agent's decision.
- After a refusal, open with the one wanted sentence.

**E3. Buttons against typed answers.** Questions with two buttons were answered in minutes. Two questions without buttons waited one day and six days. The rule "no buttons for human-only actions" added typing where the decision had long been made and only the hand was open. With no buttons, the app showed no next-step box and did not mark the session as waiting.
File: checkpoint.md.
Change: tell a decision apart from the hand that carries it out. The rule stays for the decision itself. Say what a button's label is worth as the human's words: the record quotes the question with it.

**E4. "A way to try" must not need an agent.**
- The way to try was a set of commands: right for an agent owner, wrong for this human.
- A preview the agent runs dies with the session.
- The human and the owner shared one preview pane, and the human's click moved the camera during a check.

File: checkpoint.md.
Change: always give a way that needs no running agent, such as the public site or a published preview. Announce a trial in a shared pane.

## 5. Findings on the test setup

These came from the arrangement of the test, not from the framework's rules. They explain much of the time lost.

**S1. Three roles in two sessions.** The framework knows a human and an agent; the test had a human, an owner agent and a builder agent.
- The human's permission reached the builder only through the owner. That is the root of B1 and B2.
- On 2026-12-07 the human ruled that the middle role belongs to the test setup, so this report proposes no delegate role.
- What is left for the framework is narrow: what a relayed word is worth, and the ways out (B2).
- Normal use is one owner and at most two agents back to back.

**S2. One shared usage allowance.**
- Both sessions ran on one allowance and stopped together: 16 times by 2026-12-16. The owner's timed check stopped with them.
- The weekly limit of 2026-12-10 stopped everything for five days.
- In one stretch of 30 hours the builder built for about 80 minutes.
- Every restart needed the human's hand ("Try again").
- A sceptic review cost about 0.9 to 1.2 million tokens. Reviews were cut from eight sub-agents to two when the allowance could not carry them.

**S3. Notices between sessions.**
- A builder's finished turn did not always reach the owner. The human had to point it out three times ("you did not catch the builder finish again").
- Turns the human started in the builder's session ended without a note to the owner.
- Messages queued into a working turn swallowed the wake-up.
- What helped:
  - sending no message into a working turn;
  - a timed fallback check of about 55 minutes;
  - a watcher on the builder's newest commit, which fired within seconds;
  - inspecting the repository at every wake-up.
- The relay passed on only about 400 characters of a report, so briefings travelled as files.

**S4. Permission checks belong to each session.** A quoted word does not reach another session's check.
- Restarting the builder once needed a workspace trust approval from the human (2026-12-10).
- The owner could not start a project session on a turn the human had not started.
- Each refusal was handled by stopping, telling the owner and trying no other route.

**S5. On-screen measures need the human's screen.** A hidden browser pane draws about one frame a second. So smoothness (W8) could be measured only while the human had the owner session on screen.
- It was accepted as pending on an estimate at goals 11 and 13.
- It was measured at goal 14 (running 19.2, walking 25.7) and on the public site at 0.15.0 (running 13.6, walking 18.8, bar 12).

**S6. The host tool and the host.**
- The tool discourages sub-agents for cost, while the framework invites them.
- GitHub cancelled macOS runs for lack of runners more than five times.
- A routine cleanup of the temporary folder took 47 tracked files from a review copy.
- One goal's research site refused with 403. Five hosts refused automated reading of open-access papers.

## 6. What worked and should stay

- The record kept first, with its next action, which made every stop cheap.
- The status words as far as they go, Pending above all. "Queued" was never reported as passed.
- "Say what you verified and what you did not." The builder's list of what it had not tried showed the owner where to look.
- Working in long stretches. After a refusal, the builder built the slice that needed nothing refused: "a refusal blocked a path and not the turn".
- The human's reserved list, and "a stricter recorded choice always wins".
- Acceptance, merge and release as separate words, given in one message with conditions.
- The fixed release order and the receipt tag.
- Plans with closed questions, recommendations, stop conditions and named expected failures.
- Fresh readers and trial agents, and the owner's own sample written before the evidence.
- A verdict for each review finding: fixed, answered, moved to the roadmap, open but small, or right as it is.
- The debt register for accepted problems, with "before 1.0" triggers that served as the road to 1.0.
- Sub-agents for research, review and trials. They were costly, and they paid.

## 7. Proposal for the next revision

One revision pass, as agreed. The aim is to add the missing sentences without growing the routine reading. Each change goes to the one file that owns the topic, and the total size should stay near today's 74,131 bytes, made room for by trimming. No delegate role, no tables.

### First, the changes with the most weight

1. authority.md, about refusals and relayed words (B1, B2, B3):
   - A refusal by a host control, or a site's robot check, is the human's to lift. No agent or session takes the refused step another way.
   - The ways out:
     - the human acts at the host;
     - the human sends an agent-drafted message in the acting session, marked with who drafted it and what it widens;
     - the human writes a narrow permission rule.
   - Settle host permission for routine merges with the agreement.
   - A relayed agreement takes effect on the human's confirmation in the acting session.
2. evidence.md and plan.md, about acceptance from outside the builder (A1 to A4):
   - Completeness needs an outside reference.
   - The acceptor writes its sample first.
   - A visible result has a criterion settled by a look, in the human's window, with who looks.
   - A plan with a visible result carries pictures.
   - Ask what a person would expect that the source does not cover.
   - A number the method optimises is not evidence.
   - Agreeing agents are not a source.
3. statuses.md, about the missing results (A5):
   - cancelled by the host;
   - failed and accepted as an exception, with who and when;
   - withdrawn evidence;
   - not measurable here, with who can measure it.
4. checkpoint.md, about plain questions (E2, E3, B5, A8):
   - Background in two plain sentences.
   - Observed or inferred.
   - Never credit the human with an agent's decision.
   - Quote the human only from a saved file.
   - Exceptions quote their register line.
   - Tell a decision apart from the hand.
   - A way to try that needs no agent.

### Then

5. documents.md (C2, C3):
   - The human's quoted words live in a file of their own outside the limits.
   - Homes for developer documents and source notes.
   - The handover section named.
   - A size check of the record and context for applications.
6. plan.md (A6, B4, D6, D7):
   - Each criterion's instrument and fail value.
   - Expected failures.
   - A trial before code where the material may fail.
   - Gates revised only in writing before the measure.
   - Approval by slices.
   - A download question carries sign-in, size and terms.
   - Push early in planning.
7. build.md (A2, C1, A7):
   - Save before sub-agent stretches.
   - A package commit rewrites the next action.
   - A thing that moves is checked by watching it.
   - Content traces to notes.
8. publish.md and release.md (D1, D2, D4):
   - One bounded wait for the host's checks.
   - Conditions name their runs.
   - What may proceed while the host is down.
   - The receipt's extra lines.
   - Where a later result goes.
   - Post-release documents on the next branch or on an advance word.
9. close.md (D3, D5, D6):
   - The order of close and merge, and a refused merge after the close.
   - A readiness review before 1.0, with a fresh reader.
   - Cutting a goal.
   - Leftover worktrees named for the human.
10. collaboration.md:
    - Acceptance is layered.
    - Reviewers get a fixed revision.
    - Sub-agents when the host allows and the work gains more than they cost.
11. AGENTS.md (C4): keep the trigger list. Note that a first full session reads widely, and keep the routine base small.

### Not proposed

- A delegate role. The human ruled the middle role part of the test setup.
- Rules for the usage allowance, notices between sessions or hidden panes. These belong to the tool, not the framework.

## 8. Open items

- The human's word on this report and on the revision pass. In this repository merging, version tags and releases each need it.
- The fresh-session test, pending until the human asks for it.
- open-human-body: the human's questions about facts the app states come next. Development pauses until then.
- Version 1.0 stays the human's word.
- The project's `context.md` is over its 6,000-byte limit. It is a finding here, and the builder's to fix at the next goal.

## 9. Sources

- [Field notes](field-notes.md): the tester's notes, 2026-11-30 to 2026-12-19.
- [Decisions](decisions.md): the human's words behind each decision.
- [Research brief](research-brief.md): the setup, rules and kickoff.
- The project's `docs/field-notes.md`, `docs/techdebt.md`, `docs/context.md` and its archived workstreams in `docs/workstreams/archive/2026/`, all read at `c35f283`.
- The project's release tags `live-2026-12-01` to `live-2026-12-19.3`, and its 32 pull requests.
