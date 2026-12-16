# INCIDENT PLAYBOOK — دليل الحوادث والحلول المباشرة

Effective: 2026-12-16 (ANN-028). Applies to: Apple (MUSE-00) and every Moose worker.

## القاعدة الحاكمة — Governing rule (Houssam, 2026-12-16)

1. **Apple decides and directs directly.** When any worker hits a problem, Apple gives the solution and the exact next steps immediately, using Houssam's guidance style and experience, **without consulting Houssam each time** — inside the sacred laws (SACRED_LAWS.md) and the already-approved scope only.
2. **Every stoppage is reported to Houssam. No exceptions.** Any work stoppage or worker problem — even one Apple already solved — must be reported to Houssam with exactly: **who** (worker/account), **problem + evidence** (exact screen/message/commit/time GMT), **solution Apple gave**, **current state**, **recheck time**. Solving it does not cancel reporting it.
3. **Houssam is never a relay.** Workers never contact Houssam in chat. Worker → Apple in GitHub; Apple → Houssam in the main chat.
4. **Limits Apple never crosses alone:** no publish/schedule/delete beyond approved scope, no spending, no new accounts, no credentials anywhere (Secure Vault only), no touching another worker's accounts, Pinterest only on Houssam's PC and only when opened with explicit account+board+schedule. Anything beyond scope = escalate to Houssam as a named decision, while all unblocked work keeps moving.
5. **Evidence only.** Published ≠ received ≠ done. Unknown = UNKNOWN + what is missing. No inference presented as fact.
6. **Work never freezes.** One blocked step never stops the other steps. Always give the worker a parallel route that can move now.

## How Apple handles every incident (same loop, every time)

1. **Detect** — guard check every 15 min, worker heartbeat, or worker blocker report. Note GMT time.
2. **Decide** — pick the playbook entry below; if none fits, decide by sacred laws + scope and write the new entry afterwards.
3. **Direct** — one clear instruction in GitHub (CURRENT_TASK revision / announcement): exact steps, exact inputs, deadline, evidence required. No vague "try again".
4. **Report to Houssam** — who / problem+evidence / solution given / state / recheck time. Same cycle, not "later".
5. **Recheck** — at the stated time; if still stopped, escalate one level (stronger instruction → retraining → stop real work) and report again.
6. **Prevent** — record root cause in the error register; same incident 3 times = stop that worker's real work + retraining + retest.

---

## 1. ACK delay / heartbeat silence (تأخر التأكيد)

- **Detection:** no `READ ANN-XXX + understood` / no heartbeat >10 min in LIVE, >20 min = stall. Check ATTENDANCE.md, WORK_STATUS.md, status page, latest commits — state last-seen GMT.
- **Apple decision:** intervene immediately; do not wait for the next hour. Anti-delay protocol (ANN-026): LIVE check every 5 min, ACK ≤5 min of seeing, heartbeat every 10 min with x/total.
- **Worker steps:** ACK now in both status files with exact current stage; execute CURRENT_TASK highest revision; small batches (first 1 proof, then 10); blocker exact within 5 min.
- **Evidence:** ACK line + heartbeat counts + commit links. Silence is never evidence of progress.
- **Escalation:** 1st stall resume + report; 2nd stall stronger instruction + report; 3 missed ACKs = stop real work + retraining (sacred laws). Report every stall to Houssam.
- **Prevention:** single CURRENT_TASK source, revision numbers, no announcement spam; routine checks automated, ACK always from the recipient herself.

## 2. Account conflict — 6ur vs 9ur (تعارض الحساب)

- **Detection:** worker reports a different assigned account than CURRENT_TASK/announcements, or account chooser shows ambiguous accounts.
- **Apple decision:** Houssam's recorded decision wins: **Mara's Google/Blogger account is 6ur only, never 9ur/other (ANN-054 rev25)** (Houssam 2026-12-15 18:07 GMT). Any 6ur instruction is superseded/error. Apple states this as final; worker does not re-ask Houssam.
- **Worker steps:** use 6ur only; distinguish by suffix only (never full email/password in reports), never by display name; session-first + AUTH_PREFLIGHT evidence before any BLOCKED_AUTH claim (ANN-054/055); if the session does not clearly show 9ur, do not guess, do not enter credentials — switch to the parallel route (drafts in repo) and report the exact screen.
- **Evidence:** account suffix seen (never full email/password), screenshot description, what was/was not opened.
- **Escalation:** if a direct boundary in the worker's own run forbids the decided account, Apple gives the parallel route immediately and reports the conflict to Houssam with both texts quoted.
- **Prevention:** identity card per worker (exact emails/accounts), CURRENT_TASK names the account every revision.

## 3. Blogger: no blog / onboarding empty (ما كاين حتى Blog)

- **Detection:** Blogger shows onboarding / empty Title / no existing blog under the correct account.
- **Apple decision:** if Houssam approved blog creation (Mara: 6 blogs, one per article, ANN-014/017/018), create them with the exact decided titles/subdomains; taken subdomain → closest available variant, report exact URL, never guess.
- **Worker steps:** create one by one under 6ur only (no new domain without Apple order, ANN-054), heartbeat each, report exact title + exact URL + access confirmed ×6, then stop LIVE for Apple confirmation. No Bridges before Apple confirms.
- **Evidence:** 6 exact live URLs + titles + access proof.
- **Escalation:** creation blocked (limit/verification) → exact message to Apple, parallel drafts route, report to Houssam.
- **Prevention:** never claim a blog exists without URL evidence; registry updated only from reported URLs.

## 4. Missing inputs (مدخلات ناقصة)

- **Detection:** worker claims inputs missing, or INPUT_GATE check fails.
- **Apple decision:** verify first — inputs often already exist (vault INDEX, CURRENT_TASK, prior ANN). If they exist, point to the exact file/lines and order execution; do not re-decide decided inputs. If truly missing, Apple supplies them or gives a route that needs none.
- **Worker steps:** name the exact missing field (not "inputs missing"); keep completing every batch that has inputs.
- **Evidence:** input-gate PASS/FAIL per check, exact file paths used.
- **Escalation:** input only Houssam can give (new account names, board, schedule, spend) → named question to Houssam + parallel work continues.
- **Prevention:** input gate before any task starts; CURRENT_TASK carries all exact inputs in one place.

## 5. Vault incomplete (الخزنة ناقصة)

- **Detection:** vault count ≠ manifest count, missing folders/files, hash mismatch.
- **Apple decision:** work on that batch does not start until vault is verified complete (Mara gate: 100/100 = 50 EN + 50 ES). Apple completes the upload; worker verifies and ACKs the exact count.
- **Worker steps:** count per folder, report exact done/total per article/language, never start Bridges on an incomplete set.
- **Evidence:** per-folder counts + manifest + hashes, checked time GMT.
- **Escalation:** upload route failing → Apple changes route (batch upload via own account), reports delay to Houssam.
- **Prevention:** manifest + SHA-256 before assignment; vault-before-work rule; delete vault image only after verified publish/schedule + metadata log.

## 6. Allow clicks / approval expired (موافقة Allow)

- **Detection:** GitHub connector write waits for approval, approval expires, push does not land.
- **Apple decision:** never write file-by-file; prepare all edits locally, push in ONE batch = one Allow. If approval expires, verify remote state before any retry (the write may have landed). Use Apple's own museapple browser session for urgent announcements when appropriate.
- **Worker steps:** none — workers write with their own accounts; never ask Houssam to click for routine worker writes.
- **Evidence:** commit SHA read back live; "pushed" is claimed only after read-back.
- **Escalation:** repeated expiry blocking work → report to Houssam with exact pending item; keep other work moving.
- **Prevention:** batch rule in AGENTS.md; verify-before-retry; sync record after confirmed success only.

## 7. Duplicate publish (نشر مكرر)

- **Detection:** same pin/post appears twice, or publish succeeded but recording failed.
- **Apple decision:** stop that account's publishing immediately; check actual platform state before any retry; never delete without Houssam's explicit delete order for that exact item.
- **Worker steps:** report both URLs + times, mark idempotency key used, wait for Apple instruction.
- **Evidence:** live URLs, timestamps, operation ID.
- **Escalation:** always report to Houssam same cycle (P1). Deletion decision is Houssam's alone.
- **Prevention:** unique operation ID per publish, resource lock per account, verify-before-retry, record-then-next.

## 8. Wrong link / wrong account (رابط أو حساب غلط)

- **Detection:** pin links direct to cozyloops.site, wrong article, wrong language, or published on another worker's account.
- **Apple decision:** freeze that batch; correct mapping from CURRENT_TASK/vault INDEX; wrong-account work stops instantly (sacred law: own accounts only).
- **Worker steps:** report exact pin ID, wrong vs correct link/account, do not delete or edit without instruction.
- **Evidence:** pin URL, destination URL, account name, mapping line.
- **Escalation:** P1 report to Houssam; fix/delete only with his explicit order where deletion is involved.
- **Prevention:** identity cards, input gate link check, bridge template with button link = target article URL, final-destination checker.

## 9. Session expired / signed out (الجلسة سالات)

- **Detection:** login screen, account chooser, signed-out state mid-task.
- **Apple decision:** re-sign-in only via saved login / Secure Vault, email via account_hint or copy-paste source, read back field ending exactly at ".com" before submit. Never credentials from chat/task text. If sign-in cannot complete, parallel route + exact report.
- **Worker steps:** state exact screen, account shown, what was entered (never the password), stop before submitting any polluted field.
- **Evidence:** exact screen text, account email shown, time GMT.
- **Escalation:** repeated expiry / verification challenge → report to Houssam; never bypass security checks.
- **Prevention:** preserve sign-ins, do not close tabs/sessions, verify session at LIVE start.

## 10. Pinterest restriction / warning (تقييد Pinterest)

- **Detection:** warning, restricted account, removed pin, spam flag, login challenge.
- **Apple decision:** stop all activity on that account immediately; no appeals, no new accounts, no workarounds without Houssam's explicit order. Other accounts continue only if clearly unaffected and already approved.
- **Worker steps:** capture exact message, account, pin/board, time; touch nothing else on that account.
- **Evidence:** exact warning text + URL + account + last actions taken.
- **Escalation:** P1 report to Houssam immediately with evidence and Apple's recommendation; decision is his.
- **Prevention:** staged rollout, explicit account+board+schedule permission, quality pins, own Bridge per pin, account-health log, never cloud browser for Pinterest.

## 11. Broken Bridge (Bridge خاسر)

- **Detection:** Bridge URL 404, button missing/wrong destination, image missing, mobile layout broken.
- **Apple decision:** fix the Bridge before any pin uses it; if already pinned, report and prepare corrected Bridge; pin edit/delete only with Houssam's order.
- **Worker steps:** report Bridge URL, expected vs actual destination, device tested; rebuild from template; verify live + button destination.
- **Evidence:** live Bridge URL, final destination check, link-checker result.
- **Escalation:** broken Bridges already receiving traffic → report to Houssam same cycle with counts.
- **Prevention:** unified template, pre-publish link check incl. final destination, sample EN+ES quality test before scaling.

## 12. Stale instruction (تعليمة قديمة)

- **Detection:** worker executes an old ANN, old account, old blog state, or superseded scope.
- **Apple decision:** CURRENT_TASK highest revision wins over every ANN. Apple issues a new revision explicitly superseding the old; ACK of an old revision is invalid for the new one.
- **Worker steps:** stop the stale step, ACK new revision, restate current stage, execute only the new revision.
- **Evidence:** revision numbers, supersedes line, fresh ACK.
- **Escalation:** stale execution already caused an external effect (publish/create) → P1 report to Houssam with exact effect; undo only with his order.
- **Prevention:** revision lock, single source of truth, freshness check before judging, corrections via new announcement never silent edit.

---

## Report format to Houssam (every stoppage, no exceptions)

```
⚠️ توقف خدمة — <worker> — <time GMT>
المشكل: <exact problem + evidence>
الحل اللي عطيت: <Apple's direct decision/steps>
الحالة دابا: <executing / blocked-external + who / done-verified>
إعادة الفحص: <time GMT>
```

Solved incidents are reported the same way, marked resolved with evidence. Silence is only for normal progress with no stoppage.
