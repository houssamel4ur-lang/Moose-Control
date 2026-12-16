# CURRENT TASK — MUSE-01 Mara — Gothic Pins
- Revision: 21
- Updated: 2026-12-16 GMT by Apple (ANN-048: clean task, supersedes rev20 and all earlier chain text)
- ACK: `READ ANN-048 + CURRENT_TASK rev 21 + understood` within 5 min, both status files.

## Decision in force
2 existing domains, 3 articles each. NO new blog/domain creation.
- Domain A https://gothcrochetmeshtop.blogspot.com/ = mesh + corset + spiderweb
- Domain B https://gothcrochetboleroshrug.blogspot.com/ = bolero + bell sleeve + skull
Other 3 domains reserved untouched. Language separation per Bridge post (ES/EN labels), Spanish first.

## Current step — ONE pin 002-ES only
BLOCKED_EXTERNAL: 6ur Blogger session not active in Mara's browser (account not listed, no saved login found). Houssam activates 6ur session in Mara's browser. Mara does not guess credentials, never Blogger/GitHub in Houssam browser (Pinterest only there), no chat to Houssam ever.
When 6ur active, Mara:
1. Publish ONE Bridge on Domain A, exact title `Top corto de malla negra de crochet gótico — patrón gratis`, vault image es/crochet-black-lace-mesh-crop-top/002-ES.jpg, Spanish paragraph from ANN-047, Continue `Ver el patrón gratis` -> https://cozyloops.site/posts/crochet-black-lace-mesh-crop-top/ , labels ES, mesh.
2. Verify Bridge live + Continue destination; report exact Bridge URL + evidence in both status files; STOP, wait Apple before Pinterest stage.
Idempotency: before publishing check Domain A for existing 002-ES Bridge (same title/labels); if exists reuse it, never duplicate. Record step_done event with Bridge URL as idempotency key.

## Rules (short)
Refresh ANNOUNCEMENTS+CURRENT_TASK every 5 min LIVE, heartbeat every 5 min in parallel while busy, blocker exact report in 5 min, evidence only, exact counts. History: tasks/archive/.
