# Preventing duplicate PR reviews and competing repairs

Research snapshot · 17 December 2026 · For maintainers and agents coordinating pull requests

## Decision

Use the [common PR review process](../../docs/pr-review.md) for every PR, including Shizzle. The audit supports a single coordinator, explicit completion of assigned work and bounded spending. This note records the evidence behind that choice. It does not configure a repository.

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

## Which existing controls earn their place?

| Approach | Useful property | Failure mode and resulting decision |
| --- | --- | --- |
| Every bot reviews every push | New code reaches reviewers quickly | Multiple tools repeat the same question. Reserve a scope once, count existing reports and verify affected changes only. |
| Wait for all bots | Avoids editing before feedback arrives | A rate-limited optional app can hold a PR indefinitely. Wait only for explicitly assigned mandatory work, with a deadline. |
| First reviewer to finish drives fixes | Low initial latency | Later reports can refer to superseded code. Freeze the batch after required reports arrive and designate one writer. |
| GitHub Actions alone | Reproducible tests and repository-visible check history | App triggers and terminal agents operate outside workflow groups. Use a shared assignment record and one dispatcher. |
| T3 alone | Cross-machine visibility, human decisions and provider choice | Host placement cannot reserve shared subscription quota or enforce GitHub checks. Use T3 to observe or coordinate within the common rules. |
| Fixed reviewer for every repository | Predictable operation | Coverage depends on the risk and the author's identity. Allocate questions before selecting providers. |

### Shizzle as a worked example

The [audited skill](https://github.com/mdc159/shizzle/blob/3d0b3138debd4ccf29fab25b3749a5d3c5e4ae5c/.agents/skills/drive-pr-review-convergence/SKILL.md) and [reviewer notes](https://github.com/mdc159/shizzle/blob/3d0b3138debd4ccf29fab25b3749a5d3c5e4ae5c/.agents/skills/drive-pr-review-convergence/references/reviewer-coordination.md) already describe one writer, isolated readers, reproduced findings, two repair batches and independent final verification. These address the observed timing problem. They do not establish that every external app follows the same dispatch budget. Verify automatic triggers and account usage separately.

Keep the deployment failure matrix and final whole-diff evidence where required. Keep optional reviewers off the critical path. The original generic pilot waited for a named bot roster and stopped after one batch. Neither default survives unchanged. The common process waits for required scopes, aims for one repair and caps automatic repairs at two. Use the same budget on every repository. A platform-specific tool implements a stage and cannot own a separate cycle.

Keep credentials on the trusted host. Review the [private source adapter](https://github.com/mdc159/shizzle/blob/master/.agents/skills/drive-pr-review-convergence/references/private-repositories.md) before transferring code. Verify the actual controller supports the target and fail closed if it does not.

### Provider and host selection

[T3 placement](https://t3.codes/docs/remote-access) distributes new threads for shared projects. [Usage and limits](https://t3.codes/docs/usage) helps inspect accounts. A second host does not replenish a subscription. A possible assignment mix uses GLM for bounded implementation, Kimi for caller tracing, Codex for correctness and Claude Code for recovery design. The audit did not rank these models. Check [Z.ai billing class](https://docs.z.ai/devpack/notice/api-key-management) and [Kimi plan eligibility](https://www.kimi.com/en/help/kimi-code/benefits) before dispatch.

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

The [reservation example](examples/review_budget.py) and [race tests](examples/test_review_budget.py) exercise one shared SQLite file. Sixteen competing attempts to reserve the same question produce one winner. A lost response leaves the scope reserved even if the caller switches provider. The Copilot allowance stays consumed across new revisions, machines and accounts when callers use the same PR record.

The example accepts canonical IDs and trusted information about prior requests. It does not discover automatic reviews, verify the live head, enforce account-wide capacity or release a reservation. Callers must reconcile those separately. Treat any database failure as a hold. Separate copies of the file provide no cross-host exclusion. The example does not send a request.

The [offline observation checker](examples/review_observations.py) compares two supplied snapshots. Its [synthetic tests](examples/test_review_observations.py) show the input shape. From the repository root run:

```sh
python3 -B -m unittest discover -s knowledge/research/examples
python3 knowledge/research/examples/review_observations.py < observations.json
```

Use Python 3.10 or later. To check a local JSON array of two observations, pipe it into the checker. Supply timezone-aware timestamps, stable repository and writer identities, the exact candidate, check and review SHAs, and evidence flags. Change the required-check, primary-event and blocker version identifiers whenever their underlying evidence changes, including a blocker that appears and clears between polls.

A zero exit means the observations agree. A hold, reset or stop exits nonzero. The example trusts its inputs and cannot detect missed events without reliable version identifiers. It never calls a model, starts a writer, authenticates to GitHub, verifies the underlying tests or declares a PR ready.

The offline tests exercise evidence checks only. Test real cross-host exclusion, recovery from a lost response and billing attribution separately before enabling paid dispatch. Follow the [adoption checklist](../../docs/pr-review.md#adoption-checklist).
