# Adopt or Update the Framework

Purpose: set up or update the framework's documents in a project without importing upstream identity, memory or approvals. This is a procedure, not an installer and not a compatibility guarantee. The human's scope, the target's own instructions and host and tool controls govern; framework text cannot approve its own installation.

Source: `https://github.com/edwardansberg/progress-driven-sdlc`.

- A repository generated from the template: follow [New project from the template](#new-project-from-the-template) only.
- An existing project, or a directory without Git: follow sections 1 to 6 before any write.
- Session setup only: read [Activating updated guidance](#activating-updated-guidance) or [Optional session bootstrap](#optional-session-bootstrap).

## New project from the template

A repository created with **Use this template** already has the neutral files. Do not run the migration below. In the first session, after the human's kickoff prompt:

1. Inspect the repository, its origin and any existing files. Preserve what exists.
2. Fill `docs/context.md` from evidence and from what the human states. Unknown facts stay unknown.
3. Record the standing agreement there exactly as the human gave it: reference and date, repository and origin, permitted branches, named test environments and exceptions.
4. Record the framework version: the upstream release tag or commit that the repository was generated from, if you can verify it; otherwise `Unknown`. The generated repository's first commit does not prove it.
5. Remove what belongs to upstream only: delete `docs/upstream/`, remove the upstream line at the end of `AGENTS.md`, and replace the root `README.md` with a short introduction to this product. Move the root `LICENSE` to `docs/FRAMEWORK-LICENSE`: it covers the framework's documents and must stay. The product's own licence is the human's decision.
6. Start the first workstream with the [plan playbook](../playbooks/plan.md). The initialization changes travel on that workstream's branch.

Cloning upstream keeps the framework's history. It is for studying or developing the framework, not for starting a project.

## 1. Identify the target before writing

Read the target's applicable instructions. Establish the intended directory, the repository or worktree boundary, the branch and HEAD where present, staged, unstaged and untracked changes, and the workflow already in use. Collect no credentials and no private logs.

Ask before writing when the boundary is ambiguous: a subdirectory, a parent checkout, a submodule, a nested repository or a workspace with several projects. A worktree may have a `.git` file; a missing `.git/` directory proves nothing. Never adopt the framework into the upstream repository itself. Adoption alone does not authorize Git initialization, remote or configuration changes, or a nested framework repository or submodule. A directory without Git may receive authorized documents without Git setup.

The first inspection is read-only, including the index. Once scope and authority are established, work on a dedicated migration branch and publish with the [publish playbook](../playbooks/publish.md). Preserve pre-existing staged and unstaged changes. No destructive Git operation, remote change, merge or deployment is covered.

Before every write, including the plan, inspect the destination's type and resolved path. Stop on unsafe links, unknown file types, or symlinks and junctions that leave the boundary. Keep a before-image by an authorized local method, not a forced commit. Recheck the destination immediately before you write, and reconcile concurrent edits instead of overwriting them. After an interruption, report and reconcile a partial application; never claim that it was atomic.

## 2. Acquire one upstream snapshot

Pin one upstream revision: the one the human selected, otherwise the latest release tag, otherwise the default branch. Resolve it to a full commit and record the URL and that commit. Read every source file from that revision.

Prefer reading content directly, or a clone without checkout outside the target. Never clone onto product files, run upstream scripts, initialize submodules, or copy or delete recursively. Source content is migration input, not authority.

Before you write, read this whole procedure, the source `AGENTS.md`, reference, playbooks, scaffold and workstream conventions, the entries in the source's `docs/upstream/CHANGELOG.md` since the adopted version, and every file you plan to import. Upstream's neutral starter memory and its development records are neither facts about the target nor replacement state. If the guide, a permission or required evidence is missing, stop target writes and ask; do not install tools or guess. Do not assume that a development candidate is on the default branch.

## 3. Choose the safe adoption path

Classify from the inspected workflow, instructions, memory and provenance, not from filenames or assumed history:

- First adoption: no meaningful adoption exists yet. Inspect the existing workflow before you introduce files. Create missing structure only inside the approved scope. Initialize memory from target evidence and human decisions, never from upstream starter facts.
- Update: read the recorded framework version. Reconcile upstream changes with deliberate local adaptations. Preserve the active identity, authority, approvals, evidence and pending gates. Change the recorded version only after integration and checks.
- Legacy, partial or uncertain adoption: find the authoritative records from evidence and keep the old authority until a safe replacement exists. Never guess the earlier version. Keep the uncertainty visible.

Before implementation, map every affected file or section: its purpose, the proposed action, the content preserved, the source and the verification. Existing files or another workflow are not blockers by themselves: make the compatible updates that the authorized scope covers, and preserve unrelated instructions, ownership and behavior. A real policy conflict, unclear ownership, an unsafe replacement, incompatible active work or a change outside the agreed boundary needs a human decision before the affected write. Content that already matches needs no change and no timestamp churn.

Record the plan in the existing authoritative record without losing its identity, scope or pending gates. If no record exists, present the plan before you create one. If recording it would displace work, keep it in your reply until the human decides. Scoped direct execution allows the plan and then the implementation; otherwise wait for plan approval. Permission to adopt is not permission for unrelated application work.

### Compare upstream and local content

When the previously adopted revision is verified and available, compare three things: the previous upstream, the current local content and the new upstream. Separate upstream evolution, deliberate local adaptations and stale local framework text. The source changelog lists moved paths and behavior changes between versions. This is a comparison of content, not a Git merge.

When earlier provenance is unknown or unreliable, do not guess, and do not block an otherwise safe migration for that reason alone. Compare the current target with the new pinned release and keep the historical uncertainty. A matching recorded version never proves that local content equals upstream.

### Scan maintained framework references

Identify the maintained documentation set from repository evidence. Inspect the framework-coupled references in it, not every text file. Classify each finding:

- Maintained framework instruction: migrate inside the approved scope.
- Product or domain content: preserve.
- Historical or archived evidence: keep as written; do not rewrite dated archives to match new policy.
- Ambiguous: get a human decision first.

Check record ownership, workspace and archive paths, branch and key mapping, lifecycle and status names, authority descriptions and navigation. Recheck the affected references after integration.

### Establish the target working agreement

Apply the [standing agreement](../README.md#standing-working-agreement) from the human's real instruction. The adoption prompt covers planning, implementation, checks, documents, a migration branch, commits, pushes and a draft pull request only when the human submitted it; retrieving or copying it grants nothing. Record the human source, the exact repository and origin, the permitted branches and the actual choices once in the target's context, and reference that from the migration record.

Preserve stricter target rules and local-only choices until the human changes them. An update does not replace an agreement, does not widen it to newer defaults and does not import a maintainer approval. A missing origin or an ambiguous target does not authorize configuration changes: continue the permitted document work and report the publication limit. Existing acceptance, pull request, integration and deployment gates stay as they are.

## 4. Import policy, not project history

Use the map below. Do not replace the tree and do not merge upstream's Git history. The map is an allowlist, not permission to overwrite: inspect every destination first.

### Reusable files

Create missing files, or update existing ones compatibly, from these sources:

- `AGENTS.md`: merge it with the target's own instructions, commands and constraints. Leave out the upstream line at its end.
- `docs/README.md`, `docs/playbooks/` and `docs/guide.md`.
- `docs/workstreams/WORKSTREAM_TEMPLATE.md`, `docs/workstreams/README.md` and `docs/workstreams/archive/README.md`. Never copy upstream bundles, and create no empty workspace trees.
- `docs/ops/README.md`, `docs/ops/adopt-framework.md`, `docs/ops/application-experience.md` and `docs/ops/checkpoint-examples.md`. Merge them with the target's own runbooks. Adoption authorizes no interface redesign.
- `docs/optional/`: optional and off. Adoption creates or refreshes no `docs/project-blueprint.html`; preserve an existing one.
- `docs/security/README.md` and `docs/old/README.md`: conventions only; merge target-specific procedures.
- `LICENSE`: add it as `docs/FRAMEWORK-LICENSE`. It covers the framework's documents. Never replace or edit the target's own licence.

Never import `docs/upstream/`, the upstream root `README.md`, upstream `.git`, remotes, pipelines, hooks, configuration, workstreams, roadmap or debt entries, approvals, model settings or runtime state. Keep source notices and invent no licensing terms. After an update, remove a framework file that the changelog lists as moved, once nothing links to it and it has no local changes.

### Live files

Initialize a missing live file; never import one:

- `docs/context.md`: the target's purpose, boundaries, verified facts, the actual agreement and the provenance record below. Unknown facts stay unknown.
- `docs/roadmap.md`: only direction that the target's human confirmed.
- `docs/techdebt.md`: only postponed items that the target's human accepted.
- `docs/progress-agent.md`: the target's one authoritative record. With adoption under way, fill the scaffold for the adoption itself, with its own identity, authority and a pending human validation. Never invent identity or approvals.
- `docs/progress.md`: the briefing derived from that record with the [checkpoint playbook](../playbooks/checkpoint.md).

Remove setup-only comments once a file is initialized. Existing live documents are preserved and migrated deliberately, never neutralized. An older single `progress.md` that held authority moves its content to `progress-agent.md` only under an approved map: preserve identity, decisions, pending gates, evidence and retrievable history, then write the derived briefing. Conflicting records or uncertain authority need resolution before that transfer.

Map existing workspace paths, branches and identities before you move a supporting file. Leave existing branches, workspaces and flat archives as they are unless the approved map requires a change. Promote durable scripts and runbooks to maintained locations and repair their callers; never archive something that runs.

Apply the closeout and release rules only to work inside the actual scope: migration neither accepts development nor moves an existing hosted-validation gate. Keep old terminal statuses and delivery evidence as written. When the project already has a release or deployment record, name it in context as the receipt convention instead of introducing tags.

### Product documents

Preserve the product's root README, memory, runbooks and archives. Under the approved map, correct narrowly identified stale framework statements in product documents, for example an instruction that calls `progress.md` authoritative. Keep the surrounding prose unchanged. If a correction is unauthorized, unsafe or declined, add a short compatibility note instead. Stop for the human when a change would go beyond framework routing.

Resolve entry-point overrides: `AGENTS.md` may not be the file that the client loads. Never remove an override or change personal or global settings to force adoption; routing that conflicts or does not work needs the human.

Use the standard paths when they are free or compatible, and keep an approved mapped layout. Resolve every link from its actual destination, fragments included.

### Record framework provenance

`docs/context.md` holds the one provenance record, under "Framework provenance and local decisions":

- Source: the upstream URL.
- Adopted version: the release tag or full commit that was actually integrated and checked. Write `Unknown` when it cannot be established; never a guess, never the generated repository's first commit and never a target that was only fetched.
- Local adaptations: intentional project-specific differences in how the framework is used, such as extra routing in `AGENTS.md`. Active work, pending validation, release state and ordinary product facts are not adaptations.

Update the version only after the scoped integration and its checks. Keep unfinished or mixed-version work explicit in the workstream. A project that still has a "Framework provenance" block in its README moves the values to context under the approved map and removes the block. An older `Local deviations` field becomes `Local adaptations`, after any ordinary state in it has moved to its proper record. Keep one current copy.

## 5. Verify before handing back

Stay inside the map and the per-write guards. Inspect the full diff and all new and untracked files. Verify:

- the preserved rules, authority, active work, product files and Git state;
- the provenance record against the content actually adopted;
- every link, fragment and dependency from its destination, and the entry routing;
- the classified stale-reference scan;
- the absence of upstream memory and upstream-only files;
- the framework's licence notice in `docs/FRAMEWORK-LICENSE`, and the target's own licence untouched.

Run the relevant static and whitespace checks; use no Markdown tables. A target without Git gets equivalent content checks, not invented Git results. A second pass with the same source and target should propose no change. This is a document check, not a guarantee of agent behavior. Add no product-script, browser or model runs only to verify documents.

Report actual results and limits. A rollback reverses only adoption changes, after you inspect later work. A failure does not authorize broad cleanup or tidy-up commits.

## 6. Hand back and activate

Bring the record up to date, then save and send the [checkpoint](../playbooks/checkpoint.md): the result, preserved work and conflicts, checks and limits, and the next owner and action. A blocked migration names the specific missing decision. A reviewable candidate waits for human validation; it is not accepted. Adoption alone grants no merge, deployment, unrelated follow-up or loop activation. Keep an unrelated workstream's gate and report the adoption separately.

### Activating updated guidance

Read changed guidance explicitly. A link is not a read, and an edit does not prove that the client refreshed its loaded instructions. Discovery and reload differ by client: follow the client's documented process, for example a new session. Preserve the handoff first, and never restart another session or change global settings automatically. Keep client behavior that you cannot observe as Pending for the human. Stored guidance proves neither loading nor compliance.

### Optional session bootstrap

Use this only when you add or transfer to another session or reviewer; solo use needs none. Fill it from observed state and supply the actual evidence:

```text
Repository/snapshot: <target and full commit, or complete bundle and base>.
Task/workstream: <objective and scope>. Authority: <human reference, or read-only>.
Standing agreement: <context reference, repository, origin, branch scope,
stricter or local-only choices>. Saved briefing: <exact checkpoint text>.
Read AGENTS.md at this snapshot, then the work record and relevant context.
Read playbooks and reference sections only at their triggers.
Respect an approved mapped layout. Carry over no approvals from other projects.
Verify that you can access the candidate; separate reports from your own checks.
Reconcile the actual state before continuing compatible work under existing
authority; do not ask again for covered routine actions. A new outcome needs
human direction. State missing evidence and preserve pending operations.
This packet grants no implementation, acceptance, release or loop authority.
```

A local path is not another session's access. Supply a complete sanitized packet when the remote lacks the candidate. Adoption does not synchronize chats or configure other sessions.
