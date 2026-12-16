# RULES — Single Source (Moose Control)
All cadence/account rules live HERE only. Other files link here, never restate.
## Cadence
- Specialist: hourly HH:00 GMT attendance + take Apple orders. Error/question: contact Apple immediately, stay LIVE until solved.
- LIVE phase: refresh ANNOUNCEMENTS+CURRENT_TASK every 5 min, heartbeat every 5 min in parallel (never stop work to heartbeat), ACK new ANN within 5 min, stop superseded work immediately.
- Apple: checks every 5 min in LIVE, stays online with worker until task done/released, handles several in parallel. LIVE silence >10 min = intervention + stoppage report to Houssam.
- Announcements board: checked in LIVE every 5 min (supersedes old 5h rule).
## Account assignment (single source)
| Account | Owner Moose | Status |
|---|---|---|
| Pinterest pin10 seraphinasloane (Gothic crochet by sloane) | MUSE-01 Mara | active, pilot |
| Pinterest pin08, pin09 | MUSE-01 Mara | assigned, mapping pending |
| Pinterest remaining 9 (total 12) | MUSE-01 Mara | later, only on Apple instruction |
| Blogger Domain A gothcrochetmeshtop / Domain B gothcrochetboleroshrug (6ur) | MUSE-01 Mara | active |
| GitHub musemara | MUSE-01 Mara | active |
| GitHub museapple | MUSE-00 Apple | leader, only Moose-Control write route |
Temporary responsibility transfer: recorded on the batch card, never silently.
## Browser split
Blog/GitHub only worker's own browser/accounts. Houssam browser: Pinterest only. No chat to Houssam ever — GitHub only.

## Delegation (ANN-052 rev24)
Apple decides daily work and Mara routine unblocking. Unknown submit outcome: verify before any retry (never duplicate). Every blocker names its owner and resume condition. Escalate to Houssam only for auth, permissions, budget, or outside-scope decisions. 002-ES fix: unblocks are Apple escalation; BLOCKED_AUTH stays Mara verify-inputs only — no account switch, no publish — and stop before Pinterest.
- COMMUNICATION LIVE: report, then continue the approved chain without waiting for routine confirmation.

## Blogger Auth Protocol (ANN-054 rev25) + Session-first (ANN-055, SACRED LAW 11)
- Session-first: before asking anyone for a login/password/card or declaring a session lost, check every browser/profile available for an existing signed-in session for the exact assigned account, reuse it, keep session inventory updated (site + account + browser/profile + last verified GMT), report evidence (browsers/profiles, account shown in each, check time). Only after proof no usable session exists anywhere escalate, naming the exact check. An apology is not a fix; the check is.
- Mara Blogger account is 6ur only, never 9ur/other. Blogger/GitHub only in Mara's own browser; Houssam's browser Pinterest only. Dedicated profile MARA-BLOGGER-6UR if supported (only 6ur signed in + Domain A/B bookmarks); if unsupported report exact limitation, do not remove/sign out other accounts without Apple order.
- AUTH_PREFLIGHT before every Bridge batch, after restart, after >2h gap, before scaling: report both status files GMT + profile name/NO_PROFILE_SUPPORT + active suffix 6ur YES/NO + Domain A visible YES/NO + Domain B visible YES/NO + switcher suffixes only + exact error/NONE + AUTH_VERIFIED/BLOCKED_AUTH. Session inventory + AUTH_PREFLIGHT evidence before any BLOCKED_AUTH claim. Never full email/password.
- Wrong account: stop immediately, create/publish/edit/delete nothing, never publish from wrong account. One switch attempt if 6ur listed, else one vault sign-in attempt in own browser with .com read-back. Fail = BLOCKED_AUTH exact screen, LIVE heartbeat 5 min, no retries, no Houssam-browser Blogger fallback.
- Domains: A gothcrochetmeshtop.blogspot.com = mesh+corset+spiderweb; B gothcrochetboleroshrug.blogspot.com = bolero+bell sleeve+skull; other 3 domains untouched; no new domain. Language per Bridge ES/EN labels, Spanish first.
- Pilot/rollout gates, pin quality and pacing: see ANN-054 + CURRENT_TASK rev25. Publish never authorizes delete.
