# Moose Control — Professional Agentic Architecture

Status: adopted design, ANN-110 / rev78 (2026-12-17). Controller: Apple. Scope: Moose/crochet project only. Consulted with ChatGPT in the existing Moose Control chat; Apple verified against live repo state before publishing.

## 1. Honest verdict: 6.5/10, semi-agentic

Strong: GitHub control plane, ANN/rev discipline, event log in `events/` with `event_id` as idempotency key, `schemas/`, `scripts/qc_gate.py`, scorecards, frozen counts.

Gaps keeping it semi-agentic:
1. Heartbeat-only stalls — `last_seen` can refresh while no progress happens.
2. ACK delays — no ACK deadline, escalation ladder, or unresponsive definition.
3. Pinterest PC control / auto-reopen drill is unproven — Mara has not passed it; no new pins until she does.
4. Duplicate/idempotency risk — enforced in event log, not yet on every external action (pin, bridge, edit).
5. Evidence/QC — screenshots/URLs exist but no mandatory evidence bundle or independent QC verdict per task.
6. Recovery — no written runbooks for stale lease, browser closed, duplicate detected, wrong account/board, QC fail.

Frozen counts (do not change in this rev): Bridges 30/100, Spanish 27/50, English 3/18, Germany 1/1. Previous live state ANN-109 / rev77 is preserved; rev78 only adds control rules.

## 2. Architecture (GitHub control plane, browser-only execution)

- **Apple (orchestrator):** owns ANN/rev, task assignment, lease issue/revoke, QC verdict, escalation, count changes. No agent self-assigns or changes counts.
- **Moose agents (executors):** claim only tasks leased to them, execute in browser, report evidence. No connectors, no Allow prompts.
- **State store:** this repo. `ANNOUNCEMENTS.md` = command log (newest first). `events/*.jsonl` = append-only event log. `schemas/` = contracts. `scorecards/` + `reports/` = measured outcomes.
- **Task envelope (every task):** `task_id, rev, assignee, objective, inputs, allowed_actions, forbidden_actions, idempotency_key, lease_expires_at, ack_deadline, progress_deadline, evidence_required, qc_criteria, escalation_path`.

### State machine
`ASSIGNED -> ACKED -> RUNNING -> EVIDENCE_SUBMITTED -> QC_PASS | QC_FAIL -> DONE`
Side states: `BLOCKED` (named blocker + evidence), `STALLED` (watchdog), `ESCALATED` (Apple), `ABORTED` (Apple only). No skipping EVIDENCE_SUBMITTED. DONE requires QC_PASS by Apple or a different agent than the executor.

### Leases / locks
One active lease per task and per external resource (Pinterest account, board, bridge target). Lease = assignee + expiry (default 60 min). Expired lease = task reclaimable by Apple; executor must stop and re-ACK before continuing. Two agents never hold the same resource lease.

### Idempotency
`idempotency_key = hash(task_id + action + target + content_hash)`. Before any external action, check `events/` for the key; if present, do not repeat — report `DUPLICATE_PREVENTED` with the original event_id. After acting, append the event before reporting progress. Retries reuse the same key.

### Progress watchdog (not heartbeat-only)
Heartbeat (`last_seen`) proves liveness only. Progress = state change, evidence artifact, or verified external result. Rules: ACK within 15 min of assignment; first progress within 30 min of ACK; no progress for 60 min while RUNNING = `STALLED`, Apple escalates. Three heartbeats with zero progress = stall, regardless of `last_seen` freshness.

### ACK SLA + escalation
ACK must quote `task_id + rev + lease expiry` in the agent STATUS file. Miss ACK deadline: Apple re-pings once (15 min), then marks `ESCALATED`, then reassigns or aborts. Silent agent is never assumed working.

### Evidence bundle (mandatory per task)
`task_id, rev, before_state, action_taken, after_state, URLs, screenshot_or_artifact_ref, timestamps_GMT, idempotency_key, self_qc_checklist`. Missing any field = EVIDENCE_SUBMITTED rejected, task returns to RUNNING.

### QC gates
Gate 1 schema/evidence completeness. Gate 2 content QC (crochet relevance, language, board/account match, no duplicate). Gate 3 count reconciliation (counts change only on QC_PASS, by Apple). Executor never QCs own work for DONE.

### Recovery runbooks
- Browser closed/session lost: reopen, verify account + last event_id, resume from last confirmed state; never redo a keyed action.
- Duplicate detected: stop, report both URLs/event_ids, Apple decides keep/remove; counts unchanged until decision.
- Wrong account/board: stop immediately, screenshot, BLOCKED; no compensating actions without Apple.
- QC fail: task returns with named defects; fix under same task_id, new evidence bundle.
- Stale lease/conflict: Apple revokes, reissues; loser stops.

## 3. Pinterest PC control / auto-reopen drill (Mara, gate to new pins)

Pass requires all steps, in order, with evidence bundle: (1) open Pinterest in PC browser, verify correct account; (2) navigate to assigned board, screenshot; (3) close the tab/browser; (4) reopen and return to same account/board without help; (5) confirm no pin created, counts unchanged; (6) report timestamps + screenshots. Any step failed or helped = drill not passed, retry next cycle. Until PASS: Mara creates no new pins.

## 4. Acceptance tests (measurable)

| ID | Test | Pass threshold |
|---|---|---|
| AT-01 | ACK latency | 100% ACKs quote task_id+rev within 15 min over 10 tasks |
| AT-02 | Stall detection | Injected no-progress task flagged STALLED <=60 min, 3/3 trials |
| AT-03 | Idempotency | Replayed action creates 0 duplicates, logs DUPLICATE_PREVENTED, 5/5 trials |
| AT-04 | Lease conflict | Second claim on leased resource rejected 100% |
| AT-05 | Evidence completeness | 100% DONE tasks have full bundle; incomplete rejected 100% |
| AT-06 | Independent QC | 0 DONE without QC_PASS by non-executor |
| AT-07 | PC auto-reopen drill | Mara passes all 6 steps unaided, evidence verified by Apple |
| AT-08 | Recovery | Browser-close mid-task resumes with 0 repeated keyed actions, 3/3 trials |
| AT-09 | Count integrity | Counts reconcile to QC_PASS events exactly, every rev |
| AT-10 | Escalation | Missed ACK escalates on schedule, 3/3 trials |

Score rule: 6.5/10 today. 8/10 requires AT-01..AT-06 + AT-09 passing. 9/10 requires AT-07 + AT-08 + AT-10 also passing. No score claim without test evidence in `reports/`.

## 5. Roadmap

- Phase 0 (this rev): publish architecture, ACK SLA, watchdog, evidence bundle, drill gate. Counts frozen.
- Phase 1: task-envelope + lease fields in every assignment; STATUS files quote task_id/rev/lease.
- Phase 2: idempotency check before every external action; DUPLICATE_PREVENTED events.
- Phase 3: watchdog report each cycle (progress vs heartbeat), stall/escalation log in `reports/`.
- Phase 4: Mara drill pass, then controlled pin resumption under lease + QC; acceptance-test run and scorecard update.

## 6. Explicitly unproven (do not claim)

PC auto-reopen by Mara; ACK SLA compliance; stall detection in production; duplicate prevention on live Pinterest actions; recovery after real browser loss. Each becomes proven only via its acceptance test evidence.

## 7. Alignment with live rev77 rules (supersedes any conflict above)

- ACK SLA is **5 minutes** (Law 12 / ANN-109), not 15. AT-01 threshold reads 5 min. LIVE heartbeat every 5 min; stall = no progress evidence for >10 min, not 60. AT-02 threshold reads <=10 min.
- The PC auto-reopen drill does **not** cancel rev77 work: Mara's EN next batch (031/033/047) and batch-10 pins on Houssam-PC continue under ANN-109 rules. The drill is the acceptance gate for claiming PC control is proven and for scaling beyond the current batch plan.
- Status files are the live ones: `status/MUSE-01-mara-gothic-pins.md` and `WORK_STATUS.md`. ACKs quote ANN/rev there.
- Counts unchanged by rev78: Bridges 30/100, Spanish 27/50, English 3/18, Germany 1/1.
