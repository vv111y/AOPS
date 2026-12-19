# Building a dependable agent harness

A harness decides how the model calls tools, spends a budget, waits for results and recovers after interruption. Start a comparison with a minimal read, edit, write and shell loop. Add one behavior at a time so that a failure can be traced to the change that introduced it.

The release details and measurements below come from the linked sources. The acceptance tests are proposals. No component was installed or benchmarked locally for this review.

## Make the shell's behavior testable

[Oppi at 69332e8](https://github.com/huggingface/oppi/blob/69332e8895509ca4c76d756fbe5dcd53316d23c3/extension/oppi.ts) changes four tools and the system prompt on Pi 1.2.0. Its default shell timeout is 300 seconds. Its Linux implementation tries to preserve background services when a foreground command times out. It keeps both ends of long output, saves the full log separately and shows changed lines after an edit.

The [December 17 leaderboard notes, v0.1.18](https://huggingface.co/spaces/harness-hub/harness-leaderboard/blob/main/CHANGELOG.md) explain two confounders. Oppi's authors used failures from the scored tasks to design it. Several earlier Pi runs used different limits or library versions. Use the [scripted Linux scenarios](https://github.com/huggingface/oppi/blob/69332e8895509ca4c76d756fbe5dcd53316d23c3/tests/scenarios.py) to identify useful behaviors before drawing conclusions from the ranking.

| Inject this condition in a disposable job | Require this result |
| --- | --- |
| A foreground command hangs while a fixture server is running | The command ends with an explicit timeout. The server remains available for its dependent test. |
| The job is cancelled while the server is running | The job controller stops the entire isolated workload. Confirm that the server is gone. |
| A long log contains an early error and a late summary | Both appear in the excerpt. A reported full-log path opens inside the job. |
| The log directory becomes unwritable | The result still carries the available excerpt and explicitly marks the missing full log. |
| A multi-block edit succeeds | The returned changes agree with a fresh diff. Measure redundant reads and any missed errors. |

[Pi 1.6.1](https://github.com/earendil-works/pi/blob/v1.6.1/packages/coding-agent/CHANGELOG.md) exposes `full_output_error` for failed log saves. A newer Pi baseline may already solve part of an older benchmark failure. Pin the runtime, dependencies, tool definitions and prompt for every comparison.

## Recover a CI wait after a crash

[Pi Durable 1.6.0](https://github.com/earendil-works/pi/blob/v1.6.0/packages/durable/CHANGELOG.md) lets a tool release its invocation while waiting for a signal or deadline. Its [CI webhook example](https://github.com/earendil-works/pi/blob/v1.6.0/packages/durable/test/examples/40-tool-waits-for-webhook.ts) reopens SQLite after a simulated interruption. The build service and callback registry use in-memory maps. A real adapter must separately establish what survives a restart.

1. Store a stable request key tied to the job, exact revision and check. Persist the callback registration before dispatch.
2. Submit the build with that key where supported. If the response is lost, reconcile with the provider. If the build cannot be identified, record an unknown outcome and withhold a repeat submission.
3. Save the provider's build ID and deadline. Release the worker slot. Authenticate the callback source. Match repository, check, build, attempt and exact revision. Buffer an early event until the provider confirms the build ID. A duplicate must leave the terminal decision unchanged.
4. Test a crash after submission but before saving the ID, a callback before the wait begins, a duplicate after restart, a stale result and cancellation during the wait. Count actual external builds as well as local completion records.

Two earlier fixes deserve permanent regression cases. A [scheduler repair](https://github.com/earendil-works/pi/commit/e50dc7af97b1a57d72e737b5f066260e2e946ee9) detached the pending set before asynchronous planning so a new arrival could survive the pass. Inject a notification mid-pass and verify that the next pass handles it. [Durable 1.5.1](https://github.com/earendil-works/pi/blob/v1.5.1/packages/durable/CHANGELOG.md) added read-only access at JSONL storage open. Open a copy with a torn last record in viewer mode and confirm every byte is unchanged. A harness-level flag alone came too late to prevent recovery writes.

## Give the controller custody of the budget

[Pi 1.8.0's usage API](https://github.com/earendil-works/pi/blob/v1.8.0/packages/coding-agent/docs/extensions.md#piappendusagerecord) lets an extension add child-model usage to session statistics. Pi 1.6.1 also exposed more providers' HTTP failures and retries through `after_provider_response`. These mechanisms supply observations. The controller still has to decide whether another request may start.

- **Before dispatch** reserve the maximum permitted spend for each in-flight request atomically against the parent budget. Include room for final verification. If a backend cannot bound spend, label its cost limit an estimate and enforce a separate call and time limit.
- **On return** settle each charge against a unique attempt ID. A duplicated usage notification changes nothing. An actual retry has its own ID. Keep unresolved reservations visible until reconciled.
- **At evaluation** divide all recorded spend, including failed attempts, by verified completions. Report missing charges and zero completions explicitly. Separate model prices, runtime cost and reviewer time.

For a race test, give two workers one remaining evaluation credit and release both at once. Exactly one may start. Replay the winner's receipt twice, restart the controller and check that the credit remains spent.

The [November frontier harness rerun](https://github.com/garrytan/g-harness-evals/blob/3e5d09a4daea12a365b204e4cb17e9d31f124b13/docs/benchmarks/2026-11-07-frontier-harness/report.md) shows why accounting can change a decision. On GPT-6.1 Sol, including spending on replaced outage runs moves Pi from USD 0.23 to USD 0.36 per solve while Codex stays at USD 0.34. These are list-price estimates on a Terminal-Bench 2.1 subset, with 51 scored tasks for Pi. The apparent cost ranking depends on which attempts count.

[PS-Harness, Table 4](https://arxiv.org/html/2612.22663v1) tested prompt optimization across three tasks and three seeds. With a limit of 50 evaluation rollouts, all nine PS-Harness runs stayed within budget. All 27 runs of the three specialized baselines exceeded it under their tested settings. Capped alternatives remained competitive on some tasks. Transfer the external counter and the practice of retesting previously passing examples. A rollout cap alone says little about total compute or software repair quality.

## Decide when to expand the team

[HarnessTax, §8.1](https://arxiv.org/html/2612.05657v1) changed delegation instructions in Codex with GPT-5.6 Sol at high effort on Terminal-Bench 2.0. About three workers per run tripled model cost and raised mean time from 4.4 to 5.4 minutes. The observed success rates of 63.3% without delegation and 60.0% with it were statistically indistinguishable.

[Anthropic's December scaling study, Figure 11](https://assets.claude.com/0cc541ea7ca88ae952caee54060fba473d45947d.pdf) measured progress on 14 internal tests with equal total agent-hours. The 100-agent team reached half of its final score about four times faster than the ten-agent team, using 2.5 times the output tokens. At 95% of that same reference score, the ratios were about ten times faster and 1.14 times the output tokens. This vendor study compares two large teams. Output tokens omit input and infrastructure expenses.

**Test the timing of delegation.** Compare solo execution, two workers from the start, and two workers after a single lead has reproduced the issue and identified independent work. Hold total spend and deadlines fixed. Measure time to a verified fix, including setup, queueing, integration and cleanup. The scaling study motivates this comparison but did not test delayed expansion.

## Keep telemetry failures separate from job results

The [OpenTelemetry protocol](https://opentelemetry.io/docs/specs/otlp/) permits HTTP 200 on partial acceptance. A populated partial-success response forbids retrying the batch. A zero rejection count can carry a warning. [GitHub Agentic Workflows PR 74767](https://github.com/github/gh-aw/pull/74767) illustrates how to distinguish rejected records from an unreadable response with unknown acceptance. Test both with a local collector. A failed export should leave a verified job result intact and make any missing telemetry visible.
