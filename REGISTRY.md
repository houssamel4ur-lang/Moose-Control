# Moose Control — Registry / سجل كل Muse

Last updated: 2026-12-15
Owner: Houssam El Ouardy
Leader/coordinator: Apple

## How Apple uses this registry
- One row per Muse. Apple reads this before assigning any task.
- Each Muse checks Moose Control hourly for tasks assigned by name.
- Update status whenever: task assigned, started, blocked, done, accounts/blog change.
- No article links stored here. Pin images + article links arrive inside each task.
- No passwords/secrets/tokens here ever. Email for Blog is provided by Houssam; password only via Secure Vault/saved login.
- Pinterest only inside Houssam's PC/browser. Never cloud browser.
- Each Muse: exactly 10 assigned Pinterest accounts + own Blog (owner/operator) for Bridge posts. **Exception (Houssam, 2026-12-15): MUSE-01 Mara is assigned 12 Pinterest accounts total; phase 1 starts now with only pin08, pin09, pin10, remaining 9 later on new instructions (ANN-005).**
- We provide pins + article links; Muse creates Bridge on own Blog, publishes/schedules pin linking to Bridge, verifies, reports.

## Agents

| Muse | Role / niche | Pinterest accounts | Blog | Email for Blog | Current tasks | Status | Blocker / next |
|---|---|---|---|---|---|---|---|
| MUSE-00 Apple | Leader/coordinator, all niches | — (coordinates) | — | — | Assign tasks, priorities, quality, registry, vault | ACTIVE | Mara GitHub musemara accepted; awaiting her ANN-009 ACK + Blog URL verification via her 9ur Google account + pin08/pin09/pin10 start/status report; remaining 9 accounts and missing inputs pending |
| MUSE-01 Mara — Gothic Pins (GitHub: musemara, invite accepted 2026-12-15 14:40 GMT) | Gothic crochet, pin08/pin09/pin10, goth-100-redirects | **3 active now: pin08, pin09, pin10; 9 remaining later (total 12)** | EXISTS — created/set up by Houssam 2026-12-14; URL to be verified by Mara (ANN-006) | **Houssam.el.9ur@gmail.com (9ur) — Mara's own Google/Blogger account (ANN-009); never Houssam's original account** | STEP0 (100 redirects), pin08, pin09, pin10 (mapping pending) | BLOCKED_EXTERNAL | Next Mara: attendance HH:00 GMT `READ ANN-009 + understood`, sign in to Blogger choosing her 9ur account (Houssam.el.9ur@gmail.com), verify existing Blog and report exact Blog URL/title/access in WORK_STATUS.md, start/check only pin08/pin09/pin10, stay online LIVE. Remaining 9 accounts later on new instructions. Needs from Houssam/Apple: pin08/09/10 mapping + images + article links + board/schedule (Blog already exists, created by Houssam 2026-12-14). Vault: `vault/MUSE-01-mara-gothic-pins/` (inbox empty) |

## Task board

| Task | Assigned to | Inputs provided | Status | Evidence | Next |
|---|---|---|---|---|---|
| pin08 | Mara — Gothic Pins | Account/assignment given; work inputs missing | ACTIVE NOW / BLOCKED_EXTERNAL | ANN-005 | Mara starts/checks pin08 and reports; Houssam/Apple provide mapping, image, article link, board/schedule before publish/schedule |
| pin09 | Mara — Gothic Pins | Account/assignment given; work inputs missing | ACTIVE NOW / BLOCKED_EXTERNAL | ANN-005 | Same as pin08 |
| pin10 | Mara — Gothic Pins | Account/assignment given; work inputs missing | ACTIVE NOW / BLOCKED_EXTERNAL | ANN-005 | Same as pin08 |
| goth-100-redirects STEP0 | Mara — Gothic Pins | Structure ready (6 EN + 6 ES files) | BLOCKED_EXTERNAL | Mara attendance 2026-12-15 14:28 GMT (late), GitHub musemara accepted | Mara ACK ANN-009, sign in with 9ur account, verify existing Blog URL in WORK_STATUS.md, then trial Bridge; pin08/pin09/pin10 status |

## Pin vault
- Rules/structure: `PIN_VAULT.md`. Each Muse numbered identity MUSE-XX, own section `vault/MUSE-XX-<name>/` (inbox/working/published-log), access own section only (Apple/Houssam all).
- We produce pins and drop them in his inbox; he takes from own section only, Bridge + publish/schedule + verify, logs metadata in published-log, then deletes pin image from vault to keep space. Never delete before verified publish/schedule or if blocked.

## Adding a new Muse (template)
Assign next number MUSE-XX (never reuse). Copy row above and fill: number, name, role/niche, 10 Pinterest account names, Blog URL, email provided by Houssam (address only, never password), tasks, status, blocker/next. Create `agents/<name>.md`, `tasks/<name>.md`, and vault section from `vault/_template-MUSE-XX/`.

## Daily scorecard
- Template/rules: `SCORECARD.md` — per Muse, per Pinterest account, per Blog/Bridge, filled daily by Apple from each Muse's report.
- Daily files: `scorecards/YYYY-MM-DD.md` (latest: `scorecards/2026-12-15.md`).
- Triggers: 0 clicks/saves 7 days → change/pause account; repeated errors → correction then pause; broken Bridge → fix same day; no report → NO REPORT + follow-up. Scale only with stable quality/results; start few accounts first.

## Error alerts / backup / training
- Alerts: `ERROR_ALERTS.md` — P1 فوري / P2 نفس النهار / P3 عادي، صيغة إلزامية، سجل `alerts/log.md`. تكرار الخطأ 3 مرات = إيقاف + إعادة تدريب.
- Backup: `BACKUP.md` + `backups/backup.sh` — نسخة يومية مؤرخة فـ`backups/YYYY-MM-DD/` (بلا أسرار، بلا صور pins)، آخر 14 يوم + نهاية الشهر.
- Training: `TRAINING.md` — منهج موحد 8 وحدات + اختبار تجريبي قبل أي خدمة حقيقية؛ سجل كل Muse فـ`training/`. Mara: NOT STARTED.

## Communication rule (Houssam, 2026-12-15)
- The hourly check has ONE purpose: each Muse comes to take orders/instructions from Apple.
- Separately, any Muse contacts Apple AT ANY TIME, immediately, for any error, question, inquiry or problem — never wait for the hourly check.
- When a problem needs a solution, that Muse stays online/on the line with Apple until it is solved.
- Apple checks every 15 minutes; if a Muse is on the line, Apple stays with him until the problem is resolved, then normal operation resumes.
- Apple must be able to communicate with several Muses at the same time (parallel), without dropping any of them.

## ANTI-FORGET LOCK — anti-forget lock (Houssam, 2026-12-15 — all Muses)
- Full text: `COMMUNICATION.md` § قفل ضد السهو. Training module 10 (`TRAINING.md`); included in the final prompt for every Muse.
- Every task: open record + exact next action + owner + permission/decision status. A stated next step is executed immediately, not awaited.
- "Waiting for a decision" only with a named decision + decider + re-check time; otherwise execute. A question is not a stop order.
- Checks execute: hourly (specialist) / 15-min (Apple) reviews run any executable next action, not just report it pending.
- Close only with DONE + verified evidence or Houssam's explicit cancellation. BLOCKED needs named obstacle + unblocker + re-check time.
- 3 repeat stalls = tasks paused + retraining.

## LIVE phase rule — المرحلة الحية (Houssam, 2026-12-15 — permanent, all Muses)
- The hourly check is how a Muse discovers instructions concerning him. If instructions for him exist, he immediately enters the LIVE phase with Apple.
- In LIVE phase he stays online with Apple by whatever channel is in use: receives instructions instantly, step by step; executes only the assigned step; the moment he finishes, he immediately reports where the work reached and waits online for new instructions.
- Communication in LIVE phase is instant both ways — instructions, questions, errors, progress. He never waits for the next hourly check while a task is open, and never starts the next step without Apple's instruction.
- When the work is finished and Apple releases him, he returns to the normal hourly check.
- Apple checks every 15 minutes, stays with any Muse on the line until resolved/finished, and handles several Muses in parallel.
- Flow: HOURLY CHECK -> instructions found -> LIVE (online, instant step-by-step) -> finished + released by Apple -> HOURLY CHECK.

## Attendance — الحضور (Houssam, 2026-12-15, permanent)

- **Attendance time (Houssam 2026-12-15): top of every hour GMT (HH:00 GMT)** — hourly check + attendance row at HH:00 GMT; late = record actual time + "late", never backdate.
- Hourly check = record attendance in collective ATTENDANCE.md (all workers): time GMT, Muse, instructions found?, action. No row = absence = alert. Never backdate/fake.
- LIVE work: attendance variable in separate WORK_STATUS.md: START, each STEP DONE, BLOCKED, END rows the moment they happen; stay online, report immediately, wait new instructions.
- Apple checks both every 15 min, parallel Muses; missing hourly row or LIVE silence >20min = intervene until solved. Absence 3x = stop+retrain.

## Announcements board — لوحة الإعلانات والتحديثات (Houssam, 2026-12-15, permanent)
- ANNOUNCEMENTS.md is the collective board for updates applying to all workers: work-method renewals, instruction updates, important announcements, meetings.
- Each Muse checks the board every 5 hours — its own dedicated check, separate from the hourly orders check.
- Attendance proves receipt: ATTENDANCE.md rows include the latest announcement ID read (ANN-XXX). Attendance showing an older ID after a new announcement = not received = Apple alerts/follows up until updated.
- ACK REQUIRED announcements also need explicit confirmation of understanding; apply from effective time. Absent Muse reads all announcements since his last attendance before working.
- Read confirmation is BY ANNOUNCEMENT NUMBER: attendance column exact format `READ ANN-XXX` (+ `understood` if ACK REQUIRED). No newest number = not received.

## Mara GitHub authorization (2026-12-15)
- musemara: read/write Moose-Control — ATTENDANCE.md, WORK_STATUS.md, announcements ACK, own task reports.
- No owner settings, no repo deletion, no collaborator/settings changes, no Houssam original account.

## No direct contact with Houssam (ANN-004, 2026-12-15)
- Mara and every Muse are FORBIDDEN to contact Houssam directly in chat for anything — no messages, instructions, questions, reports, alerts, or requests of any kind. Communication is only with Apple inside Moose-Control on GitHub. If something needs Houssam's intervention, the Muse tells Apple inside GitHub (WORK_STATUS.md / task report / alerts), Apple tells Houssam in Apple's chat, and Houssam then acts. Houssam is never an intermediary between Apple and any Muse, and no Muse ever asks Houssam to relay anything.

## Mara account phase (ANN-005, 2026-12-15)
- Total assignment remains 12 Pinterest accounts.
- Start now with only the 3 already given: pin08, pin09, pin10.
- Remaining 9 accounts are given later when new instructions arrive; Mara must not invent/open/touch other accounts before then.

## Mara Blog correction (ANN-006, 2026-12-15)
- Mara's Blog already exists: Houssam created/set it up for her on 2026-12-14. Previous "NOT CREATED YET / Blog email missing" records were wrong and are superseded.
- Mara must verify the Blog and report its exact URL in WORK_STATUS.md on GitHub; do not create a new Blog.

## Mara Blogger sign-in (ANN-008, 2026-12-15)
- Houssam already signed Mara into Google and into the Blogger site in her browser; she has her email and everything needed. Her 16:05/17:03 "Blogger signed out / no Blog URL" blocker is superseded: she must click Sign in with Google, choose her own account, complete the steps, open the existing Blog, and report exact Blog URL + title + owner/operator access in WORK_STATUS.md, then continue STEP0 in LIVE phase.
- No new Blog, no passwords/codes in GitHub/chat, never Houssam's original account.

## Mara Google account = 9ur (ANN-009, 2026-12-15)
- Mara's own Google/Blogger email is **Houssam.el.9ur@gmail.com** (the 9ur account). She must remember this permanently and choose it in every Google account chooser.
- Both accounts may display the name "Houssam" — identify by email, not name: **9ur = Mara's; Houssam's original account is never hers** and must never be chosen/used by her.
- Next: Mara signs in to Blogger with 9ur, opens the existing Blog, reports exact Blog URL/title/access in WORK_STATUS.md, ACK `READ ANN-009 + understood`.

## Mara start 100 Bridges (ANN-010, 2026-12-15)
- Houssam told Apple 18:16 GMT Mara confirmed the Blog; Apple fresh check 18:17 GMT found no Blog URL/title/access confirmation and no READ ANN-009 in GitHub yet (latest Mara row 18:02 GMT BLOCKED). Chat confirmation does not count (ANN-004).
- ANN-010 orders Mara to start now in LIVE phase: record Blog URL/title/9ur access + `READ ANN-010 + understood` in WORK_STATUS.md, then ONE trial Bridge (EN 001-EN, mesh article), verify button, report Bridge URL + 1/100 trial, stop and stay online for Apple's Step 1 release. Remaining 99 only step by step on Apple instructions. No Pinterest publish/schedule in this step.

## Per-Moose status pages (ANN-012, 2026-12-15)
- Each Muse has his own status page in `status/` (plan, execution stage, heartbeat at every step); Apple follows progress from there. Template: `status/_template-MUSE-XX.md`.
- MUSE-01 Mara: `status/MUSE-01-mara-gothic-pins.md` — created 2026-12-15 18:22 GMT, stage BLOCKED before trial Bridge, redirects 0/100, awaiting her immediate heartbeat update + READ ANN-012.


## CORRECTION ANN-029 (2026-12-16 01:34 GMT)
Mara account = **6ur only**. Apple erred on 9ur; all 9ur instructions superseded/error. Step A: create 6 Blogger blogs under 6ur (ANN-018 titles/subdomains), report title+URL x6, stop LIVE. Bridges after Apple confirms. Pinterest untouched. ACK `READ ANN-029 + CURRENT_TASK rev 2 + understood` within 5 min.
