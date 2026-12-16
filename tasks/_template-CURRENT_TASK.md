# CURRENT TASK — <MUSE-ID> <name>
- Task ID: <unique>  Revision: <n> (supersedes rev <n-1>; ACK of old rev invalid for new rev)
- Authority: <Houssam/Apple decision + date>
- Allowed: <exact operations>  Forbidden: <exact>
- Inputs (input gate PASS required): target, images+count+manifest, links, language, schedule
- Resource locks: <account/browser/blog reserved by this task; no second worker on same resource>
- Idempotency: every publish/schedule has unique operation_id; before any retry, verify actual external state; never duplicate.
- Acceptance + evidence required: <exact>
- Anti-delay: LIVE check 5m, ACK 5m, heartbeat 10m x/total, batches of 10, blocker exact in 5m.
- Events: write each step once to events/<MUSE-ID>/ (append-only).

## Permanent keepalive + onboarding gate (ANN-096 rev64, Law 13 amendment — every current/future Moose, account, profile)
- Onboarding gate before real work: authorised assignment + inventory row (slot_id | account_label | surface | designated PC/profile/tab-group route) + independent active keepalive task per profile/account + first light check with HELD evidence + LOST->RECOVERING->HELD drill PASS (STOP/PAUSE blocks reopen) + ACK of ANN-096 within 5m of first seeing (seen/answered GMT + revision). Any missing item = BLOCKED onboarding / BLOCKED_MAPPING, no real work.
- Keepalive during assignment: independent task per profile/account in parallel; light check (read-only, no state change, no random browsing/spam) + heartbeat every 5m (supersedes any 10m heartbeat above), parallel, must not stop work: heartbeat_at_gmt | moose_id | slot_id | account_label | surface | pc/profile/tab refs | HELD/LOST/RECOVERING/UNKNOWN | evidence | next_check_gmt | ANN/rev.
- Auto-reopen: no task stays active 24h continuously. FINISHED/CONTROL_DROP -> immediately open a new tab in own tab group/profile, regain Pinterest/account control, match environment before opening and account/board after, resume from last confirmed checkpoint (stable operation_id, no duplicate). STOPPED/PAUSED by Apple/Houssam -> auto-reopen forbidden. One operating tab per slot + dedupe; retry limits/escalation per Law 13 amendment.
- Zero-impressions check: CANCELLED permanently by Houssam — never perform, never a gate/stop reason/required evidence. Duplicates: NO DELETE ever; inventory + one canonical record, extras excluded from counts.
