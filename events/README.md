# Event Log — single source of truth (ANN-027, 2026-12-16)
One event = one JSON file in events/<MUSE-ID>/, written ONCE by the actor. ATTENDANCE/WORK_STATUS/status pages are views generated from events (scripts/generate_views.py); never edit views by hand once a Muse is migrated.
Event fields: event_id (unique, idempotency key), ts_gmt, muse_id, type (attendance|ack|heartbeat|step_done|blocked|error|publish|schedule|verify|decision), task_id, revision, summary, done, total, evidence, blocker.
Rules: append-only, never edit/delete an event (correction = new event), ACK only from recipient, heartbeat must carry real progress x/total.
Migration: Mara stays on CURRENT_TASK rev1 + status files until Apple announces rev2; events run in parallel, no break.
