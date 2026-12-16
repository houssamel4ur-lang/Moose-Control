# Moose ID Card — Template V1

> Design adopted (ChatGPT proposal, Apple-approved, ANN-069 / CURRENT_TASK-mara rev39, 2026-12-16).
> **A card is a generated view / index, never source of truth.** If card and source disagree, the source wins, the card is marked CONFLICT, and work stops on the mismatched field until Apple resolves it.

## 1. Identity rules

- **ID is stable and never reused.** One Moose = one permanent ID (e.g. `MUSE-01`) for life, across niche, slot, language, account-ref and lifecycle changes. A retired ID is never reassigned to another Moose.
- File name: `cards/<ID>-<name>.md` (lowercase name). This template: `cards/TEMPLATE-moose-id-card.md`.
- **QR: deferred.** No QR code in V1. Any future QR may only point to a private, login-required view — never to a public page carrying card data, and never encode secrets.
- Lifecycle values: `PLANNED | ACTIVE | PAUSED | BLOCKED | RETIRED` (as evidenced in source, not assumed).

## 2. Privacy — public repository

- **Never** put passwords, full email addresses, secrets, tokens, cookies or session data on a card.
- Refer to accounts only by **slot / account refs** already public in this repo (e.g. `pin10`, an already-public handle). Add **no new sensitive linkage** beyond what is already public.
- `UNKNOWN` is a valid value. **Never assume zero** (or any number/state) for an unobserved field — write `UNKNOWN` plus what evidence is missing.

## 3. Freshness

Every card carries one freshness state, computed against its sources at `observed_at`:

| State | Meaning | Action |
|---|---|---|
| `CURRENT` | Every front field matches its source at the stated revision | Usable as an index; still verify before acting |
| `STALE` | A source has a newer revision/event than the card reflects | Regenerate before relying on it |
| `UNKNOWN` | A required source could not be observed | Do not assume; obtain evidence |
| `CONFLICT` | Card and source (or two sources) disagree | **STOP** on the mismatched field; report to Apple; source wins |

**Stop-on-mismatch:** any mismatch between card and source = `CONFLICT` handling above. Never silently overwrite a source from a card, and never edit another Moose's status file to make a card agree.

## 4. Provenance — every field

Each front field (or field group) records:

- `source_ref` — repo path / URL / commit the value was read from;
- `observed_at` — actual GMT date-time the source was read (never backdated);
- `revision` — task revision / ANN / commit the value belongs to.

## 5. Update rule — event-driven

Regenerate (or patch with new provenance) the card on any of these events, not on a fixed schedule alone:
new task revision or ANN for this Moose; ACK received/missed; control change (HELD/LOST); slot/language/board/domain change; batch start/finish; count change (Bridges/pins/vault); permission/gate change; incident opened/closed; lifecycle change. Hourly checks verify freshness; they do not by themselves rewrite unchanged fields.

## 6. Front of card (one page)

Copy this block; keep it to one page. Replace `<...>`; use `UNKNOWN` where unobserved.

```markdown
# <ID> — <Name> — Moose ID Card V1

| Field | Value |
|---|---|
| ID / Name | <ID> / <Name> (ID stable, never reused) |
| Niche | <niche> |
| Lifecycle | <PLANNED/ACTIVE/PAUSED/BLOCKED/RETIRED> |
| Lead | Apple |
| Executor | <executor Moose> |
| Reviewer | Apple (lead review) / <other reviewer or UNKNOWN> |
| Current slot | <slot ref only> |
| Language / board / control | <language> / <board> / <HELD/LOST/UNKNOWN + verified how> |
| Verified task revision | <CURRENT_TASK file> rev<N> + ANN-<NNN> |
| Permission state | <what is permitted / gated / forbidden right now> |
| Evidence | <key live URLs / commits> |
| ACK control | <latest ACK rev + time; pending rev if any> |
| Next step | <exact next step> |
| Owner (next step) | <owner> |
| Counts | <done/total per stream; UNKNOWN never 0-by-assumption> |
| Freshness | <CURRENT/STALE/UNKNOWN/CONFLICT> @ <observed_at GMT> |
| Provenance | source_ref + observed_at + revision per field group (see Appendix A) |
```

## 7. Appendix (refs only — sources stay authoritative)

- **A. Provenance table:** field group | value summary | `source_ref` | `observed_at` (GMT) | `revision`.
- **B. Registry ref:** `REGISTRY.md` (+ `registry.json` if present) row for this ID.
- **C. Task ref:** `tasks/CURRENT_TASK-<name>.md` current revision + governing ANN in `ANNOUNCEMENTS.md`.
- **D. Batch refs:** `batches/…` cards in scope (current/next), with status.
- **E. Log refs:** status/heartbeat file, `WORK_STATUS.md`, `ATTENDANCE.md` (refs only; card author never edits another Moose's status).
- **F. Domain refs:** assigned Bridge domains + article/destination refs.
- **G. Article refs:** destination article(s) in scope.
- **H. Vault ref:** vault path + evidenced count.
- **I. Laws:** applicable `SACRED_LAWS.md` law numbers (e.g. 11/12/13) — cite, do not restate from memory.
- **J. Scorecard ref:** `SCORECARD.md` / `scorecards/…` if present, else `UNKNOWN`.
- **K. Incidents:** open incident refs, else `none evidenced` / `UNKNOWN`.

## 8. Generation checklist

1. Read sources fresh (registry, task, announcements, status/log, batch, vault index) — note `observed_at` GMT.
2. Fill front from evidence only; `UNKNOWN` where missing; no zero-assumption; slot/account refs only; no secrets/full emails.
3. Cross-check every front field against its source; set freshness; on mismatch mark `CONFLICT` and stop/escalate.
4. Commit via the authorized editor identity only; read the committed card back live and verify it matches.
