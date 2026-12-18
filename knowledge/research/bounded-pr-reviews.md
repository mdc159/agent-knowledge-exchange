# Preventing duplicate PR reviews and competing repairs

Research snapshot · 17 December 2026 · For maintainers and agents coordinating pull requests

## Decision

**Keep one coordinator and one writer per PR.** Let independent reviewers inspect the same candidate in parallel. Give the writer a consolidated set of reproduced findings. A comment, CI rerun or quota reset does not by itself authorize another model call, repair or push.

Start with the [repository operating procedure](../../docs/agent-operating-procedure.md) and the target repository's current instructions. This note explains a pattern and records evidence. It does not install automation, grant permissions or replace required reviews. If a repository already owns review convergence, use that coordinator, ledger, budget and stop condition. Do not launch a competing T3 workflow, GitHub bot or local writer.

## What the history shows

The question was whether a burst of review activity meant hundreds of repeated paid reviews, and how much work could move into deterministic checks. A GitHub history audit covered 482 distinct PRs in 32 repositories under one owner, from March 2025 through December 2026.

| Measurement | Result | Interpretation |
| --- | ---: | --- |
| Submitted review records | 1,117 | Includes summaries and records associated with replies |
| PRs with multiple bot identities | 133 | Multiple sources contributed feedback |
| PRs with multiple bots on the same commit | 128 | Shared coverage, without proof of simultaneous execution |
| Copilot submissions | 189 on 189 PRs | No repeated submitted Copilot review on one PR in this sample |
| Copilot PRs with another bot present | 82 | Check existing coverage before requesting more |

The other records came from the owner account (437), Codex (164), Cubic (156), CodeRabbit (128), Greptile (42) and Cursor (1). Account attribution cannot distinguish a human from a tool using that account. A separate search of 33 PRs by the author outside the owner scope found four additional Copilot submissions. Those PRs are excluded from the table.

A closer look at eight deliberately busy public PRs found 881 inline comments, comprising 481 new threads and 400 replies. Only 76 of 480 review records started at least one thread. A summary without inline findings may still reflect substantial work. Do not convert these counts into a cost estimate or a quality ranking.

### Two ways the numbers mislead

1. **Replies inflate counts.** [Shizzle #63](https://github.com/mdc159/shizzle/pull/63) had 127 records, including 111 from the owner account. The remaining 16 came from Cubic and CodeRabbit. No submitted Copilot review appeared. On [#7](https://github.com/mdc159/shizzle/pull/7), CodeRabbit had 27 records, but only seven records across all reviewers opened threads.
2. **Late feedback can concern older code.** On 5 November at 03:27:23 UTC an [owner response](https://github.com/mdc159/shizzle/pull/63#pullrequestreview-5779479840) referenced commit `79fa3be`. At 03:28:17 [Cubic submitted](https://github.com/mdc159/shizzle/pull/63#pullrequestreview-5779486819) on [its parent](https://github.com/mdc159/shizzle/compare/d18e4dd...79fa3be). Five submissions with new threads on that PR referenced an earlier position in the commit list than a revision already represented in the review history. Verify ancestry when history diverges. Reproduce each concern on the current candidate before acting.

### Reproduce the analysis without exporting conversations

1. Search GitHub for `user:OWNER is:pr sort:created-desc`. Record the cutoff and deduplicate by repository and PR number. Partition large searches by date and check the retrieved count against GitHub's total.
2. Page through reviews including author, state, submission time and commit. Compare returned lengths with totals. Two PRs exceeded the initial 100-review page here. Count distinct bot identities per PR and per full commit SHA. Normalize REST and GraphQL bot login differences. Keep unknown identities separate.
3. For PRs [#2](https://github.com/mdc159/shizzle/pull/2), [#4](https://github.com/mdc159/shizzle/pull/4), [#7](https://github.com/mdc159/shizzle/pull/7), [#47](https://github.com/mdc159/shizzle/pull/47), [#57](https://github.com/mdc159/shizzle/pull/57), [#63](https://github.com/mdc159/shizzle/pull/63), [#66](https://github.com/mdc159/shizzle/pull/66) and [#67](https://github.com/mdc159/shizzle/pull/67), page through inline comments. Separate replies by `in_reply_to_id`. Count distinct `pull_request_review_id` values among thread starters. Compare submission times with PR commits, push events and available check timestamps. A commit timestamp alone cannot establish when GitHub received the push.
4. For billing, reconcile provider usage records with timestamps, product, account, trigger and PR where available. Inspect personal and repository or organization [Copilot automatic review rules](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review), draft reviews, new pushes, other installed apps and agent watchers. The audit did not inspect invoices or private app dashboards. Current settings cannot establish historical triggers.

## Convert repeated findings into tests

These examples from [PR #47](https://github.com/mdc159/shizzle/pull/47) show where scopes overlap. Treat them as hypotheses until reproduced. A test should fail against the faulty behavior and pass against its correction.

| Evidence | Test to keep in the target repository |
| --- | --- |
| [Greptile](https://github.com/mdc159/shizzle/pull/47#discussion_r3949526483) and [Codex](https://github.com/mdc159/shizzle/pull/47#discussion_r3949577585) both flagged stale receipts | Submit the same input twice. A previous receipt cannot complete the new attempt. |
| [Codex](https://github.com/mdc159/shizzle/pull/47#discussion_r3949577587) and [Cubic](https://github.com/mdc159/shizzle/pull/47#discussion_r3949629783) flagged NaN | Reject nonfinite durations before publishing, including both infinities. |
| [Copilot](https://github.com/mdc159/shizzle/pull/47#discussion_r3949483996) flagged swallowed errors | Fail immediately on permanent denial, retry missing data within a bounded timeout. |
| [CodeRabbit](https://github.com/mdc159/shizzle/pull/47#discussion_r3949650364) flagged dry-run mutations | Record all writes against a fake store and assert zero mutations on every dry-run path. |
| [Codex](https://github.com/mdc159/shizzle/pull/47#discussion_r3949577572) flagged competing imports | Synchronize two attempts at a barrier. Verify isolated staging and one consistent publication. |

Use CI for formatting, types, invariants and repeatable faults. Save independent review for intended behavior, cross-component assumptions, missing tests and failure paths. For integration claims beyond CI, follow the [production-shaped verification example](../deployment/vm-twin-verification-harness.md).

## Alignment with Drive PR Review Convergence

The [skill at the audited revision](https://github.com/mdc159/shizzle/blob/3d0b3138debd4ccf29fab25b3749a5d3c5e4ae5c/.agents/skills/drive-pr-review-convergence/SKILL.md), its [reviewer coordination reference](https://github.com/mdc159/shizzle/blob/3d0b3138debd4ccf29fab25b3749a5d3c5e4ae5c/.agents/skills/drive-pr-review-convergence/references/reviewer-coordination.md) and the [current execution plan](https://github.com/mdc159/shizzle/blob/master/goals/pr-review-convergence-loop/plan.md) are the source of truth for Shizzle. Re-read the target checkout before use. Its verifier owns the final decision.

| Step | Existing contract | What a helper may do |
| --- | --- | --- |
| Establish ownership | One remote head, one writer, isolated audit and test readers on the same candidate | Display the owner and exact SHA. Stop on a conflicting owner. |
| Intake | Independent review is primary. CodeRabbit and Cubic are advisory. Greptile is retired. | Collect available reports once. Never wait on advisory quota or completion, revive a retired reviewer or order a second full review. |
| Repair | Deduplicate and reproduce. Use at most two coherent repair pushes. | Supply one evidence packet to the writer. Never spend a batch on a repeated comment. |
| Validate | Run required CI, independent whole-diff review of the final candidate and the relevant failure matrix | Record check identities and the reviewed SHA. A guide, an approval count or a provider score cannot substitute. |
| Stop | No reproduced P0/P1, no outstanding required human finding and evidence for every disposition | After two batches, escalate remaining blockers. Otherwise observe unchanged state twice one minute apart. Stop before merge. |

Use the skill's own renderer, sandbox controller and trust boundaries. Keep credentials on the trusted host. The default public clone path must fail closed on private source. Check the [private repository adapter](https://github.com/mdc159/shizzle/blob/master/.agents/skills/drive-pr-review-convergence/references/private-repositories.md) and actual controller support before transferring code. Never put a long-lived credential into an untrusted sandbox.

The initial generic prototype waited for a named bot roster and allowed one repair batch. Both conflict with this contract. **Do not install that pilot on Shizzle.** No separate bot collection workflow or writer ledger is needed there.

### Finding record and decision

Keep a stable source ID, source link, first-seen SHA, affected operation, claimed severity, reproduced severity, evidence, owner and disposition. Group equivalent concerns by invariant and failure scenario. Preserve all source links under the same finding. Distinguish fixed, stale or already fixed, not reproducible, false positive, duplicate, deferred follow-up and blocked. Resolve a thread only after evidence fixes or disproves its concern.

An advisory P2 comment alone cannot reset convergence. A reproduced blocker can, regardless of who reported it. Restart the quiet interval after changes to the head, required checks, primary review event or reproduced blockers. Report the exact SHA, checks, independent review, findings, test coverage, observation times, remaining risks, sandbox state and recommended merge method. Return READY TO MERGE, NOT READY or BLOCKED under the skill's rules. Never infer permission to merge.

## Applying the pattern elsewhere

1. **Check ownership before dispatch.** Identify the repository's policy, required checks, owner, writer and existing bots. For a new system, serialize by repository and PR. Reserve each assignment atomically using base, head, scope and reviewer account. A new push invalidates stale results, but must not silently replenish the PR's repair budget.
2. **Separate required and optional work.** Require explicit completion from every assigned mandatory scope on the same candidate. Missing evidence means hold or escalate at timeout. A reply, emoji or summary alone is insufficient. Collect optional reports opportunistically. On failure, preserve partial evidence, verify the old job stopped and authorize only uncovered work.
3. **Consolidate before editing.** One writer claims the batch exactly once. Check the remote head before claiming and again before any authorized push. Do not let independent writers race on different hosts. On crash, reconcile live processes and remote state before reclaiming ownership. A local SQLite lock works only for participating clients sharing that database.
4. **Choose scope by risk.** Where policy permits, use deterministic checks and a human skim for mechanical changes, one independent reviewer for ordinary changes, caller tracing across contracts for broad changes, and separate correctness and recovery scopes for critical changes. A reviewer who writes a fix becomes an author. Preserve the repository's final review requirement even for small deltas.
5. **Budget by subscription account.** Check existing coverage, plan eligibility, active jobs and the most constrained quota window. A proposed pilot reserves the last 30% for broad or critical work and pauses below 15%. Unknown capacity requires a decision. No silent paid fallback. Track reset time and actual route. These numbers are trial settings, not provider limits.
6. **Choose the machine separately.** [T3 placement](https://t3.codes/docs/remote-access) can distribute new threads for shared projects. [Usage and limits](https://t3.codes/docs/usage) helps inspect accounts. Moving a job cannot refill a shared subscription. Check the physical host behind containers, virtual machines and remote test targets. Reserve memory and CPU for services. Queue heavy tests if capacity is unknown.

One optional allocation experiment uses GLM for bounded implementation, Kimi for caller tracing, Codex for correctness and native Claude Code for recovery or design review. Rotate away from the author. The historical identities cannot rank these models. Confirm [Z.ai billing class](https://docs.z.ai/devpack/notice/api-key-management) and [Kimi plan eligibility](https://www.kimi.com/en/help/kimi-code/benefits) before using a route. Avoid duplicate native and hosted reviews.

## GitHub Actions and T3 responsibilities

Keep regression tests in the target repository. Use separate concurrency groups for supersedable checks and deployment. For example, this fragment applies **only** to a read-only PR validation workflow.

```yaml
on:
  pull_request:
    types: [opened, synchronize, reopened, ready_for_review]
permissions:
  contents: read
concurrency:
  group: pr-validation-${{ github.workflow }}-${{ github.event.pull_request.number }}
  cancel-in-progress: true
```

Do not cancel a production transaction this way. [GitHub concurrency](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency) controls jobs sharing a group. External apps and local agents operate independently. Keep a single parent [PR watch](https://t3.codes/docs/source-control). A wake-up reads state. It does not issue a fresh review. Avoid pairing a watch with another workflow that independently dispatches the same work.

Where the target lacks coordination, pilot [manual dispatch](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow) with read-only PR metadata and trusted default-branch code. Pin the requested revision, reject stale heads and set a finite timeout. Do not execute untrusted PR code with write access or secrets. Avoid posting a comment for every poll. Review [Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) before rollout.

## Validate before adoption

The [offline observation checker](examples/review_observations.py) compares two supplied snapshots. Its [synthetic tests](examples/test_review_observations.py) show the input shape. From the repository root run:

```sh
python3 -B -m unittest discover -s knowledge/research/examples
```

Use Python 3.10 or later. To check a local JSON array of two observations, pipe it into the checker. Supply timezone-aware timestamps, stable repository and writer identities, the exact candidate, check and review SHAs, and evidence flags. Change the required-check, primary-event and blocker version identifiers whenever their underlying evidence changes, including a blocker that appears and clears between polls.

A zero exit means the observations agree. A hold, reset or stop exits nonzero. The example trusts its inputs and cannot detect missed events without reliable version identifiers. It never calls a model, starts a writer, authenticates to GitHub, verifies the underlying tests or declares a PR ready.

In a separate local prototype, 16 concurrent start attempts produced one winner. Another 16 competing repair claims produced one winner. That test covers a single shared database only. Before any rollout, replay duplicate and out-of-order events, an intervening push, missed reports, quota exhaustion and a writer crash. Require zero duplicate paid assignments, zero stale writes and a bounded stop for each failure. Withdraw the pilot on any violation and return control to the existing owner.
