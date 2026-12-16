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
| GitHub musemara | MUSE-01 Mara | active; Mara ACK/heartbeat herself as musemara in her status files |
| GitHub museapple | MUSE-00 Apple | leader; Apple writes ONLY as museapple via the web editor, never connector/owner account |
Temporary responsibility transfer: recorded on the batch card, never silently.
## Write / ACK path (ANN-061)
- Apple writes Moose-Control ONLY as museapple, web editor only, never connector/owner. Apple never edits Mara status.
- Mara ACK/heartbeat herself as musemara in her status files (`WORK_STATUS.md` + `status/MUSE-01-mara-gothic-pins.md`). Nobody ACKs or heartbeats on Mara's behalf.
- CI (`.github/workflows/moose-control.yml`) is read-only verification/display only: `contents: read`, no git commit/push, never writes as museapple or any Moose.
## Browser split
Blog/GitHub only worker's own browser/accounts. Houssam browser: Pinterest only. No chat to Houssam ever — GitHub only.
## Delegation (ANN-052 rev24)
Apple decides daily work and Mara routine unblocking. Unknown submit outcome: verify before any retry (never duplicate). Every blocker names its owner and resume condition. Escalate to Houssam only for auth, permissions, budget, or outside-scope decisions. 002-ES fix: unblocks Apple escalation; BLOCKED_AUTH stays Mara verify-inputs only — no account switch, no publish — and stop before Pinterest.
- COMMUNICATION LIVE: report, then continue the approved chain without waiting for routine confirmation.
## Blogger Auth Protocol (ANN-054 rev25) + Session-first (ANN-055, SACRED LAW 11) + Blogger proof (ANN-061)
- Session-first: before asking anyone for a login/password/card or declaring a session lost, check every browser/profile available for an existing signed-in session for the exact assigned account, reuse it, keep session inventory updated (site + account + browser/profile + last verified GMT), report evidence (browsers/profiles, account seen in each, check time). Only after proof no usable session exists anywhere escalate, naming the exact check. An apology is not a fix; the check is.
- Mara Blogger account is 6ur only, never 9ur/other. Blogger/GitHub only in Mara's own browser; Houssam's browser Pinterest only. Dedicated profile MARA-BLOGGER-6UR if supported (only 6ur signed in + Domain A/B bookmarks); if unsupported report exact limitation, do not remove/sign out other accounts without Apple order.
- AUTH_PREFLIGHT before every Bridge batch, after restart, after >2h gap, before scaling: report both status files GMT + profile name/NO_PROFILE_SUPPORT + active suffix 6ur YES/NO + Domain A visible YES/NO + Domain B visible YES/NO + switcher suffixes only + exact error/NONE + AUTH_VERIFIED/BLOCKED_AUTH. Session inventory + AUTH_PREFLIGHT evidence before any BLOCKED_AUTH claim. Never full email/password.
- Wrong account: stop immediately, create/publish/edit/delete nothing, never publish from wrong account. One switch attempt if 6ur listed, else one vault sign-in in Mara's own browser. Failure: BLOCKED_AUTH + exact screen, LIVE heartbeat 5 min, no retries, escalate Apple.
- Blogger proof before scaling (ANN-061): AUTH_PREFLIGHT evidence AND two no-publish recovery tests, Mara's own browser only, evidence in both status files, publish/edit/delete nothing during either test: (1) reopen the MARA-BLOGGER-6UR profile/session and prove the correct 6ur session with Domain A+B visible (AUTH_VERIFIED); (2) wrong/missing session case must stop as BLOCKED_AUTH before any edit. No scaling until both tests pass with evidence.
- Domains (settled naming, ANN-061 — article IDs are the vault INDEX IDs, links are the CozyLoops article URLs): A gothcrochetmeshtop.blogspot.com = mesh `crochet-black-lace-mesh-crop-top` https://cozyloops.site/posts/crochet-black-lace-mesh-crop-top/ + corset `crochet-goth-corset-lace-top` https://cozyloops.site/posts/crochet-goth-corset-lace-top/ + spiderweb `crochet-spiderweb-lace-gothic-top` https://cozyloops.site/posts/crochet-spiderweb-lace-gothic-top/; B gothcrochetboleroshrug.blogspot.com = bolero `crochet-lace-bolero-shrug` https://cozyloops.site/posts/crochet-lace-bolero-shrug/ + bell `crochet-bell-sleeve-gothic-top` https://cozyloops.site/posts/crochet-bell-sleeve-gothic-top/ + skull `crochet-skull-granny-square-top` https://cozyloops.site/posts/crochet-skull-granny-square-top/. "shrug" belongs only to the bolero ID/domain name, "bell sleeve" only to the bell ID — never list shrug/sleeves as separate articles. Other 3 domains reserved untouched, no new domain. Language per Bridge ES/EN labels, Spanish first.
- Pilot/rollout gates: ANN-058 is the sole pilot pin spec; no Pinterest retry until Houssam re-share + Apple explicit clearance in a later CURRENT_TASK revision (rev31/ANN-061). Bridges 1/100, Pins 0. Publish never authorizes delete.
