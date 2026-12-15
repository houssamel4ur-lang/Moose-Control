# TASK LOCK — القفل المحكم ضد توقف المهام
Installed 2026-12-15 by Houssam's order: «خدم و دير شي قفل محكم لتفادي هاد تغرات».
Root failure it closes: 2026-12-15 Rotini — Google sign-in enabled, assistant stated the next step
(connect app + rebuild APK) but did not execute it, and the 15-min guard misclassified the task
as "waiting Houssam's decision". A reminder that only wakes is not a lock. This system forces execution.

## The one law
**Say it = lock it = do it.** If the assistant states a next step that lies inside authorization
Houssam already gave, it MUST start executing that step in the same turn (directly or by spawning
workers/browsers in parallel) before the reply ends. Ending a turn with a plan, a promise, or
"next we will…" and no running work is a lock violation.

## Authorization inheritance
- A question from Houssam («شن دبا؟», «فين وصل؟») never revokes earlier authorization
  («تكلف نت بكلشي», «فعل», «خدم»). Prior authorization carries until Houssam explicitly stops it.
- Answering the question does not discharge the task. Answer + keep executing.

## Allowed states (only these five)
1. `EXECUTING` — requires: owner/worker, started_at, last_heartbeat, next_check ≤ 15 min away.
2. `SCHEDULED` — requires: future fire time + job/mechanism id. Not a parking lot for undated work.
3. `BLOCKED_EXTERNAL` — requires ALL of: exact missing thing, who alone can supply it,
   the exact question asked to Houssam, and asked_at timestamp. No asked question = not blocked.
4. `DONE_VERIFIED` — requires evidence: file path, live URL check, test result, or delivered link.
   Partial completion is still EXECUTING with the remaining step named.
5. `STOPPED_BY_HOUSSSAM` — requires his stop words + date. Only Houssam stops a task.

Forbidden states/labels: "waiting decision" (generic), "pending", "in progress" with no worker,
"next step" with nothing running, "will do later" with no schedule.

## Blocker test (all must be checked before BLOCKED_EXTERNAL)
A task may be blocked ONLY if at least one is true:
- (a) irreversible/external action needing fresh permission: delete, publish, send, pay, submit;
- (b) a secret/input only Houssam holds (password paste, phone number, his PC/browser, his choice
  between real options that change the outcome);
- (c) a scheduled time that has not arrived;
- (d) tool failure after a real retry and one alternative route.
Everything else is EXECUTING. If the blocker is a question, ask it in the same turn — one short
question — and keep every other independent lock moving in parallel. One blocked lock never
freezes the rest.

## Heartbeat & stall rule (replaces the old >1h threshold)
- EXECUTING locks heartbeat at least every 15 min (worker progress, file change, or status entry).
- No heartbeat for >20 min = STALLED. The guard run that finds it MUST resume or reassign it
  in that same run — reporting alone is forbidden. First stall: resume silently.
  Second stall of the same lock: resume + report to Houssam in Darija what stalled and what was done.
- No lock may sit silent >1h under any classification. BLOCKED locks are re-surfaced to Houssam
  once per day max (no spam), SCHEDULED locks fire at their time or escalate.

## Guard run protocol (every 15 min, cron task-completion-guard-hourly)
1. Read `ledger.json` in this folder. Run `validate_lock.py`. If it FAILS, fix/resume the
   offending locks in this run; a run may not conclude "nothing stalled" on a failing ledger.
2. Cross-check MEMORY + goals + tracking + active workers for work missing from the ledger;
   add any missing lock before concluding.
3. Resume/reassign every STALLED lock; distribute independent work across parallel workers/browsers.
4. Update heartbeats/states/evidence in `ledger.json`; append the run log.
5. Report to Houssam ONLY: a finished result, a true blocker needing his input, or a second stall.
   Silence otherwise. Report in Moroccan Darija, Arabic script.

## Closure
DONE_VERIFIED only with evidence a third party could check. "Worker said done" without the
file/link/test/live check is not evidence — verify, then close.

## Moose Control inheritance
Every Muse (Apple + each specialist) works under this same lock: hourly check = collect orders;
any error/question = contact Apple immediately and stay online until solved; Apple checks locks
every 15 min and handles several Muses in parallel. A specialist's stalled lock is Apple's stall.
