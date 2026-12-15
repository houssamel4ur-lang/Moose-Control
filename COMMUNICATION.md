# Moose Control — Communication rule

## Communication rule (Houssam, 2026-12-15)
- The hourly check has ONE purpose: each Muse comes to take orders/instructions from Apple.
- Separately, any Muse contacts Apple AT ANY TIME, immediately, for any error, question, inquiry or problem — never wait for the hourly check.
- When a problem needs a solution, that Muse stays online/on the line with Apple until it is solved.
- Apple checks every 15 minutes; if a Muse is on the line, Apple stays with him until the problem is resolved, then normal operation resumes.
- Apple must be able to communicate with several Muses at the same time (parallel), without dropping any of them.

Status flow: NORMAL -> ONLINE-WITH-APPLE (problem open) -> RESOLVED -> NORMAL. Apple 15-min check scans for ONLINE-WITH-APPLE first.

## قفل ضد السهو — ANTI-FORGET LOCK (Houssam, 2026-12-15 — إلزامي لكل Muse بلا استثناء)
السبب: مهمة تقالت خطوتها الجاية وما تنفذاتش، حيت تعتبرات «كتسنى قرار» وهي ما كانتش كتسنى حتى قرار. هاد القفل كيمنع تكرارها:
1. **كل مهمة عندها سجل مفتوح:** المهمة + الحالة (OPEN/BLOCKED/DONE) + الخطوة الجاية بالضبط + شكون مسؤول عليها + واش خاص إذن/قرار ولا لا. ما كايناش مهمة بلا خطوة جاية مكتوبة.
2. **الخطوة الجاية المعلنة = التزام بالتنفيذ:** إلا قلتي «الخطوة الجاية هي X» خاصك تنفذ X فوراً، ماشي تسنى. القول بلا تنفيذ = سهو = خطأ.
3. **«كتسنى قرار» خاصها قرار مسمى:** ما يمكنش تعلّق مهمة على «قرار» عام. خاص تسمي القرار بالضبط، وشكون غادي ياخدو، وإمتى غادي تعاود تسول/تتحقق. إلا ما قدرتيش تسميه، راه ما كاين حتى قرار كيتسنى — نفّذ.
4. **السؤال ماشي أمر توقيف:** سؤال بحال «شنو دابا؟» ما كيوقفش الخدمة وما كيلغيش الإذن اللي تعطى قبل. غير أمر صريح «وقف/حبس» من Houssam كيوقف، وغير فالنطاق اللي تسمى.
5. **التذكير خاصو ينفذ، ماشي غير يفيّق:** كل فحص (كل ساعة للمتخصص، كل 15 دقيقة لـApple) خاصو يراجع المهام المفتوحة وينفذ أي خطوة جاية قابلة للتنفيذ فوراً، ماشي غير يبلغ بلي باقية واقفة.
6. **الإغلاق غير بالدليل:** المهمة كتسد غير بـDONE + دليل متحقق منو، ولا بإلغاء صريح من Houssam. «بديت/كنخدم عليها» ما كيسد والو.
7. **الحظر خاصو يكون حقيقي ومسمى:** BLOCKED = عائق بالضبط + شنو خاص باش يتحل + من عند شكون + وقت إعادة التحقق. حظر بلا هادو = سهو متخفي.
8. **قبل ما تسالي أي رد/جلسة:** راجع لائحة المهام المفتوحة: أي مهمة قابلة للتنفيذ وما تنفذاتش = نفذها دابا ولا سجل علاش بالضبط ما تقدرش.
تكرار السهو 3 مرات = إيقاف مهام داك Muse + إعادة تدريب (نفس قاعدة تكرار الخطأ).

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

## No direct contact with Houssam — ممنوع التواصل المباشر مع Houssam (ANN-004, Houssam 2026-12-15, permanent, all Muses)
- Mara and every Muse are FORBIDDEN to contact Houssam directly in chat for anything — no messages, instructions, questions, reports, alerts, or requests of any kind. Communication is only with Apple inside Moose-Control on GitHub. If something needs Houssam's intervention, the Muse tells Apple inside GitHub (WORK_STATUS.md / task report / alerts), Apple tells Houssam in Apple's chat, and Houssam then acts. Houssam is never an intermediary between Apple and any Muse, and no Muse ever asks Houssam to relay anything.
- ممنوع على Mara وكل Muse يتواصل مع Houssam مباشرة فالشات لأي سبب كان — لا رسائل، لا تعليمات، لا أسئلة، لا تقارير، لا تنبيهات، لا طلبات. التواصل غير مع Apple داخل Moose-Control فGitHub. إلا كانت شي حاجة خاصها تدخل Houssam، Muse كيقولها لـApple داخل GitHub، وApple كتقولها لـHoussam فالشات ديالها، وHoussam كيدخل يدير داكشي. Houssam ماشي وسيط بين Apple وأي Muse.
- Escalation path: Muse -> Apple inside GitHub -> Apple -> Houssam in Apple's chat -> Houssam acts. Never Muse -> Houssam, never Houssam as relay.
