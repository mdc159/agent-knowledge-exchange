# One pull request review process

Use this process for every PR, from a typo to a production migration. The repository supplies the checks, risk boundaries and required approvals. GitHub, T3, a local skill or a person can coordinate the work. **Choose one coordinator for the entire PR.** Everyone else submits evidence to that coordinator. Only one writer changes the candidate.

This is the proposed cross-repository standard. Adoption changes no GitHub protections, app settings or authorizations by itself. The [history audit](../knowledge/research/bounded-pr-reviews.md) explains the evidence and limitations.

## The cycle

| Stage | Responsible party | Advance only when |
| --- | --- | --- |
| 1. Register | Coordinator | The PR has one owner, one writer, the exact base and head, and a record of existing checks, requests and reports. |
| 2. Check | CI | The relevant deterministic checks pass. Fix a known failure before paying for analysis. Drafts get no automatic model requests. |
| 3. Assign | Coordinator | Each required question has an independent reviewer or existing evidence for that candidate. Reserve remaining work before dispatch. |
| 4. Collect | Readers in parallel | Each mandatory reviewer delivers a final report for the same candidate. Optional feedback is welcome until triage. |
| 5. Decide | Coordinator | Each material concern has a disposition and evidence. Combine duplicates. If fixes are needed, give the writer one batch. |
| 6. Verify | Writer and independent reviewer | The corrected head passes checks and independent verification. Repeat only for new or remaining blockers within budget. |
| 7. Hand off | Coordinator | Re-read the remote revision, checks, decisions and human approvals. Report the outcome and stop before merge. |

**A notification is a reason to read state. It never authorizes a review, reply, fix or push.** A workflow, comment and T3 watch that all see the same event must converge on the same record.

## Choose scope, not a different workflow

Classify by the worst credible failure. A one-line permission change can be critical. Use the highest row that applies. The numbers below are proposed ceilings for initial automated assignments, not targets or vendor limits.

| Change | Deterministic evidence first | Initial independent review |
| --- | --- | --- |
| Routine documentation or generated output | Links, formatting, reproducible generation, human skim | Zero model calls by default |
| Standard behavior | Build, unit tests and a regression for the changed behavior | One reviewer for correctness |
| Broad or multi-repository contract | Compatibility, caller and integration tests | One reviewer traces producers and consumers. Add a specialist only for a documented gap. |
| Critical access, billing, destructive data changes or deploys | Negative tests, failure injection, recovery or rollback evidence | Two independent scopes for correctness and failure recovery, plus required human sign-off |

Use existing human or automated evidence where it meets the scope. If only one independent provider is eligible for two critical scopes, get an independent human or hold. A person or provider that materially wrote the change cannot independently review that code. A reviewer who edits becomes an author.

A repository profile names required CI checks, affected runtime surfaces, mandatory human roles, advisory sources, test isolation and any stricter verification requirements. It does not add another event loop. Existing mandatory checks and approvals always apply. If an external requirement exceeds the budget, report the conflict for a human decision. Never silently skip it.

## Control spend across the entire PR

- **Copilot defaults to zero unsolicited requests and at most one review per PR without explicit approval for more.** Count a pending, automatic or already completed review against that allowance. A changed SHA, another machine, a failed check or a reopened PR does not reset it. Do not request Copilot for every push. If a fresh review is mandatory after a change, ask for a budget decision or use another permitted independent route.
- One provider per question. Count automatic app reports before asking a second service to cover the same ground. Use a single batch of concurrent independent assignments. A second provider needs a distinct question. Do not ask reviewers to debate each other.
- Check plan eligibility, included quota, reset time and existing jobs by subscription account across machines. Start with one active paid assignment per account. Unknown entitlement or uncertain prior dispatch means hold. Never switch silently to metered APIs or extra credits.
- **Maximum two automated repair batches per PR.** Prefer one. After each changed candidate, allow at most one targeted independent verification per affected required scope. For broad, critical or explicitly required whole-diff review, verify the complete final candidate. Reuse unchanged evidence with its original SHA and explain why it still applies. Never copy an approval to a new head. Escalate an unresolved blocker after batch two.
- Review budgets persist through retries, reassignment and coordinator restart. Log any operator-approved exception with scope, limit and expiry. More notifications cannot replenish a budget.

For a standard PR with one author, one assignment and one repair, the normal cost is one initial review and at most one follow-up. If Copilot handled the initial review, use a qualified human or a different permitted reviewer for the follow-up. A clean PR ends after the first pass.

## Make concurrency explicit

The durable record belongs to the repository and PR number. The candidate ID contains the base and head SHAs. For each mandatory scope record its owner, assignment ID, provider account alias, dispatch state, completion evidence and reviewed revision. Keep cumulative counts, finding IDs, writer claims and decision times. Never record credentials or full provider transcripts.

1. Atomically reserve a scope by PR, candidate and question **before** calling a provider. A different provider cannot claim the same question while it is reserved. Count concurrent jobs on the actual host, including containers and virtual machines using it.
2. A duplicate event returns the existing reservation. If a process crashes between dispatch and confirmation, mark the outcome unknown and reconcile provider history. Never resend on timeout alone. If no proof is available, stop for a person. A local lock works only for clients sharing that lock.
3. Accept each mandatory receipt once. It must identify the reviewer, scope, exact revision and final report. Replies, emoji, an isolated inline comment and a quiet timer are insufficient. Optional reports never block on quota. On a missed mandatory deadline, pause and escalate the missing scope.
4. Freeze the collected feedback. Only the winner of an atomic writer claim may implement the agreed batch. Check head and base again before writing and before any authorized push. If either changed, discard the claim, preserve the budget and reassess. Never reclaim an expired lease without accounting for the old writer.
5. Group findings by violated invariant, affected operation and failure scenario. Record all source links, first-seen SHA, reproduction, severity and disposition. A late report on old code enters triage only if the concern still applies. A confirmed blocker reopens verification within budget. A repeated suggestion cannot restart the cycle.

Use deterministic required checks and explicit completion wherever possible. When asynchronous sources need a quiet window, compare two clean snapshots at least a minute apart. Restart the window only for changes to the candidate, required checks, primary review or reproduced blockers. Waiting is never a substitute for required evidence.

## Examples using the same cycle

| Profile | How the common stages apply |
| --- | --- |
| Knowledge or documentation | Verify links, public boundaries, examples and applicable repository review requirements. Avoid a second bot summary when existing feedback covers the change. |
| Library or application | Run tests on the pinned revision. One reviewer checks behavior and callers. After a fix rerun affected tests and verify the delta. |
| Deployment, including Shizzle | Use the existing sandbox writer and readers for isolation, required CI, failure matrix and independent final whole-diff review. CodeRabbit and Cubic supply optional evidence. Greptile is retired there. Use the same Copilot limit, common ledger, two-batch ceiling and final human handoff. Do not register a parallel owner. |

The Shizzle skill provides useful implementation tools. Its provider choices and sandbox platform are not universal defaults. Conversely, its presence grants no exemption from review costs, deduplication or concurrency controls.

## Report and stop

Report **READY FOR HUMAN DECISION**, **HOLD** or **BLOCKED** with PR, base/head, risk, checks, completed and missing scopes, unresolved findings, repairs used, paid dispatches, residual risk and next owner. Map a repository's existing readiness label to the same evidence. Hold on stale or unavailable evidence. Block on an unresolved material defect with exhausted budget or an unresolved authority decision. End watches on closure or abandonment. No automatic merge.

## Adoption checklist

1. Inventory effective personal, repository and organization review rules, installed bots, workflows, local agents and watchers. Choose one dispatcher. Document mandatory versus advisory roles. With approval, remove duplicate dispatch triggers, including automatic re-review of every push. An Actions concurrency group cannot disable an external app.
2. Replay historical PRs using saved evidence. Simulate duplicate deliveries, reversed completion order, a changed head, exhausted quota and a crash after dispatch. Confirm zero repeat charges initiated, zero stale writes and a bounded stop. Test without live provider calls.
3. Pilot on a low-risk repository before wider rollout. Track confirmed defects, duplicate assignments, review latency, initial and follow-up calls, repair batches and actual billed usage. Stop automated dispatch on any unauthorized spend or conflicting writer. Keep required CI and human review active.
