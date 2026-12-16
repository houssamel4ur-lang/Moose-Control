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
