# Pull request review options under consideration

**Information only · 18 December 2026. No decision has been made on any part of this design.** Even whether to use one cross-repository process is open. This note carries no authority to change an existing procedure, configure a service, assign a reviewer, spend quota or start a pilot.

The [history audit](bounded-pr-reviews.md) describes past activity. It cannot determine which future arrangement would work best. The alternatives below include retaining existing arrangements.

## Where coordination could live

| Option | Potential benefit | Open question |
| --- | --- | --- |
| Existing repository practices | Minimal disruption | Can independent triggers and account limits be observed across projects? |
| Common process with repository-specific checks | Similar expectations across different kinds of work | Which differences justify different gates or budgets? |
| GitHub Actions as coordinator | Versioned checks and visible outcomes | How would external apps and agents honor a shared reservation? |
| T3 or another coordinator with repository CI | Shared view of workers and human decisions | How would it recover from a disconnect or a second coordinator taking ownership? |
| Human-led dispatch | Explicit control over requests | Would the queue become a bottleneck? |

## Free, included and metered reviews

Public terms are context, not confirmation of an account's entitlement. Visibility, open-source eligibility, installed apps, plan, reset window, remaining allowance and the kind of output all matter. No account-specific allowance or charge was established.

- [CodeRabbit plans](https://docs.coderabbit.ai/management/plans) distinguish free PR summaries and limited IDE or CLI reviews from the review features available to eligible open-source projects. A private PR summary alone says little about coverage of a change.
- [Cubic's October 2026 update](https://www.cubic.dev/blog/introducing-free-and-open-source-plans-in-cubic) described a Starter allowance of 20 PR reviews per organization per month and public repository access under fair use. Its [pricing page](https://www.cubic.dev/pricing) lists paid plans. Whether the historical allowance applies to a particular account or private repository remains unverified.
- A review included with a subscription can still consume a shared allowance. A second machine may draw from the same account. Hosted CI minutes, review requests and provider credits are separate units.

| Possible timing | Potential advantage | Trade-off |
| --- | --- | --- |
| Included reviews first | Existing findings could narrow later requests | Slow or unavailable tools may delay necessary review |
| Included reviews alongside other readers | Shorter elapsed time | More overlapping findings and possibly redundant spend |
| Included reviews last | A second perspective on a stable candidate | Late findings may reopen work and cannot reduce earlier spend |
| Existing feedback only, or no additional bot | Fewer triggers and no extra dispatch by the coordinator | Some risks may receive less independent scrutiny |

No ordering, vendor, repository visibility change or plan purchase is proposed for execution.

## An illustrative cycle

One scenario gives a coordinator a PR record containing the base and head revisions, owner, checks, requested questions and existing reports. CI could run first. Independent readers could investigate different questions in parallel. A writer could wait for the assigned reports, combine equivalent findings and apply one coherent correction. Verification could then focus on affected behavior or revisit the entire change. A final handoff could list remaining gaps for a person.

Alternatives include sequential review, a time-bounded collection window or explicit human triage for every correction. The trade-off is between elapsed time, stale findings, missed defects and repeated requests.

| Example change | Evidence that might help | Possible additional review |
| --- | --- | --- |
| Documentation or generated files | Link checks, formatting, reproducible generation | Human skim or no extra model call |
| Bounded behavior change | Build, unit tests, focused regression | Independent correctness check |
| Multi-repository contract | Compatibility and integration tests | Caller and dependency tracing |
| Authorization, billing, destructive data changes or deployments | Negative tests, failure injection, rollback evidence | Separate correctness and recovery assessments |

The rows illustrate differences in scope. They do not define required reviewers, approval levels or exemptions. Shizzle is one source of observations, with no decision to adopt, replace or exempt its current process.

## What a pre-PR build could settle

The [Shizzle VM verification record](../deployment/vm-twin-verification-harness.md) describes a media fetch that passed stubbed tests but omitted a cookie in a real HTTPS session. A reviewer might spot the credentials setting. A browser can demonstrate whether the signed-in user can actually play the track. Both address authentication, but they answer different questions.

### Worked example for discussion

Suppose a change touches the player, relay and login flow. One possible sequence follows. No part is a selected gate.

1. **Define success before building.** A signed-in listener can play a sample. Muting vocals silences that channel while the master still carries sound. A second, unauthorized session cannot control playback. A green button or an HTTP success alone would miss part of the requirement.
2. **Check the candidate before opening the PR.** A clean checkout could run types, unit tests and targeted regressions, then build the release artifact once. A disposable sandbox could test the packaged app against real dependencies. Where the risk depends on TLS, cookies, proxy routing or multiple services, a VM or isolated VPS could reproduce those details. One environment that covers both jobs could suffice. A VPS alone says little about fidelity.
3. **Exercise failure paths.** A browser could play a fixture, disconnect the relay, reconnect and repeat the mute. Measurements could show whether the intended channel changed and whether an old command replayed. A failed assertion could go back to the author with a minimal reproduction. A runner outage would leave the result unknown. A bounded retry after recovery could avoid a fresh review cycle.
4. **Carry evidence into the PR.** A short report could identify the base and head commits, artifact digest, dependency lock, environment image and configuration, test version, results, gaps and redacted traces. If the merge candidate differs, the report describes the older candidate. A trusted CI job could verify provenance and reuse equivalent evidence where allowed. A self-reported pass alone cannot satisfy required checks.
5. **Ask about residual risk.** A reviewer could look for session ownership mistakes during reconnect or a missing negative case. Two reports of one defect could become one finding. A plausible report could become a test that fails before the fix and passes afterward. An unreproduced high-impact concern could go to a person with the uncertainty recorded.
6. **Verify the fix and stop.** A copy edit might only need a rendering check. A relay change could require rebuilding and repeating the two-session test. Changes to authentication, dependencies, migrations, the base branch or shared infrastructure could invalidate broader evidence. If coverage is unclear, a full rerun may be cheaper than proving equivalence. Once required checks hold for the current candidate and material findings have a disposition, a person could decide whether to merge. A timeout, unresolved blocker or exhausted budget could pause the cycle without another automatic dispatch.

The [audit of Shizzle PR #47](bounded-pr-reviews.md#regression-test-ideas-from-repeated-findings) gives another example. Two reviewers flagged stale receipts. A reusable regression could complete attempt A, start B with identical input, deliver A's receipt late and verify B stays pending until its own receipt arrives. The next reviewer could investigate a different failure mode.

### Capacity and isolation

A coordinator could reserve a worker before starting a heavy build, counting guests against their physical host. Independent readers could share an immutable artifact while each test gets isolated data. A queue could defer work when memory, CPU or disk headroom is low. A deadline and cleanup job could reclaim temporary resources after cancellation. Obsolete results could remain attached to the old revision without triggering repairs on the new one.

A possible sandbox boundary would use synthetic data, restricted network access, no production credentials and a disposable environment. Private source would stay on authorized infrastructure. A destructive migration exercise could run on a throwaway database and include a restore check. A real device may still be necessary for hardware-specific behavior.

A comparison could track defects first found by each layer, overlap, defects missed until release, flaky reruns, elapsed time, compute minutes and actual billed reviews. The history alone cannot establish the savings or justify a particular sandbox provider.

## Budget and concurrency questions

- Would a cap per PR, per revision, per risk class or per account best constrain repeated work? An example with one Copilot reservation per PR could reduce repeat charges but miss a significant late change. A manual exception could introduce delay. No cap is selected.
- Would zero, one or two repair batches be appropriate before human intervention? A fixed ceiling bounds a loop but may leave unresolved defects. Any actual adoption would need to account for existing mandatory checks.
- Should one writer wait for explicit completion from all assigned readers or only selected scopes? If an optional reviewer is late, what evidence justifies reopening the work?
- Could a shared record distinguish a duplicate delivery from a genuinely new question? One possible key combines repository, PR, base, head and scope. A separate PR-wide count could survive pushes, restarts or provider changes.
- What happens after a lost response? A reservation could remain on hold until someone reconciles provider history. That reduces accidental retries but could strand an assignment.
- Would checking a candidate twice a minute apart reveal meaningful changes? The example cannot detect events that neither observation records. Explicit completion signals could be more useful.
- Could a host reservation account for containers and virtual machines sharing physical resources? Model quota and available CPU or memory may place different constraints on the same job.

## Possible evaluation, if separately authorized

Historical replay could compare elapsed time, confirmed findings, stale responses, duplicate assignments, actual provider charges and human effort. Useful failure cases include reversed completion order, an intervening push, a missing reviewer, an exhausted account and a crash after dispatch. A local simulation cannot prove cross-machine enforcement or provider billing. No rollout, benchmark, review request or configuration change is authorized by this note.

## Own hardware, hosted CI and disposable sandboxes

Research snapshot, 18 December 2026. These are placement ideas only. No runner registration, private source transfer, spending or change to release permissions is authorized.

### Where Shizzle spent time

- In a [documentation update on December 17](https://github.com/mdc159/shizzle/actions/runs/44675978042), five CI jobs ran, including the player job. Their recorded durations totalled about seven runner-minutes in under four minutes of parallel execution. Production deployment was skipped. This predates the latest selective release change. The sample does not establish that every historical documentation edit rebuilt the API image.
- [PR #70](https://github.com/mdc159/shizzle/pull/70) separated component selection from general validation. The [CI workflow](https://github.com/mdc159/shizzle/blob/99c3b9d21ff2d836c8f01aa2d38e1c5befbd5924/.github/workflows/ci.yml) still builds the player and runs browser tests. On master, the [planner](https://github.com/mdc159/shizzle/blob/99c3b9d21ff2d836c8f01aa2d38e1c5befbd5924/deploy/vps/plan_release.py) compares against the last successful release. With a known baseline and only recognized documentation changes, the [release workflow](https://github.com/mdc159/shizzle/blob/99c3b9d21ff2d836c8f01aa2d38e1c5befbd5924/.github/workflows/deploy-vps.yml) can skip both the API image and deployment. Pending runtime changes can carry forward. Uncertain scope can require a full build. The [merge run](https://github.com/mdc159/shizzle/actions/runs/50253398876) did build the API image on GitHub. The VPS received the release. A later docs-only run would help verify the new path.
- [PR #69](https://github.com/mdc159/shizzle/pull/69) reports that an expired approval left a fix pending. Its regression test renders Compose and checks specific public port bindings. This illustrates two independent questions. Is the configuration correct? Did the approved revision actually reach the server? A deployment record showing the running digest and health check could help answer the second. A new review cannot renew a release approval.

[GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) lists standard hosted compute for public repositories as free. Shizzle was public and the sampled jobs used standard Ubuntu runners. Moving those minutes in-house would save no Actions compute charge. Private repositories may consume included usage and incur overages. Larger runners, storage, other providers and review quotas warrant separate accounting. No invoice or account allowance was inspected.

### Possible placement by question

| Question | Candidate environment | Trade-off |
| --- | --- | --- |
| Does the change build from scratch and pass shared checks? | Standard hosted CI | Clear shared result, with setup time and possible private usage costs |
| Does the packaged Linux stack survive an upgrade and rollback? | Disposable VM on owned Linux hardware with matching architecture and services | Reusable image cache and local control, with resource contention and maintenance |
| Does the native client install, play audio and handle devices? | Owned Windows and Mac machines for their respective OS, browser and driver paths | Real peripherals and OS behavior, limited parallel capacity and possible disruption to a user |
| Can several independent reproductions run at once? | Short-lived local guests or authorized external sandboxes | Isolation and burst capacity depend on the runtime. Verify networking, container support, quotas, data handling and cleanup |
| Does real routing work after a restart? | Isolated staging VPS with representative DNS, TLS and firewall rules | Higher network fidelity, recurring cost and risk of drift |

Ownership and isolation are separate choices. An owned machine can host a disposable sandbox. A public PR can contain arbitrary code. [GitHub's security guidance](https://docs.github.com/en/actions/reference/security/secure-use) describes the risks of persistent self-hosted runners. An option is to leave untrusted contributions on hosted runners and restrict local work to vetted candidates inside isolated guests without personal sessions, production access or a route into the private network.

For later discussion, a low-cost investigation could replay changed paths against prior CI outcomes before skipping any checks. It could compare proposed skips with failures, including shared lockfiles, generated docs, workflow edits and unknown paths. A separate capacity record could group VMs by physical host, reserve headroom for interactive work and queue heavy tests when busy. Measuring queue time, energy, operator effort and actual billable usage separately would show where local hardware adds coverage or saves money.
