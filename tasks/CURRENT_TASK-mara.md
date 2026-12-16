# CURRENT TASK — MUSE-01 Mara — Gothic Pins
- Revision: 23
- Updated: 2026-12-16 GMT by Apple (ANN-051: unify BLOCKED_AUTH, evidence 05:59 GMT, supersedes rev22)
- ACK: `READ ANN-051 rev23` within 5 min, both status files.

## Decision in force
2 existing domains, 3 articles each. NO new blog/domain creation.
- Domain A https://gothcrochetmeshtop.blogspot.com/ = mesh + corset + spiderweb
- Domain B https://gothcrochetboleroshrug.blogspot.com/ = bolero + bell sleeve + skull
Other 3 domains reserved untouched. Language separation per Bridge post (ES/EN labels), Spanish first.

## Current step — ONE check, ONE pin 002-ES only
- Status unified: `BLOCKED_AUTH` (evidence 05:59 GMT). Batch: `batches/BATCH-002ES-pilot.md` Owner Mara.
- Mara one check only: if 6ur present + switch allowed in her browser, she selects/activates it herself (not Houssam, not Apple); else STOP — do not retry until condition changes.
- Report exactly one of: `AUTH_VERIFIED` Domain A, or `BLOCKED_AUTH` reference (exact screen text shown).
- Only after AUTH_VERIFIED: publish exactly ONE 002-ES Bridge on Domain A, exact title: Top corto de malla negra de crochet gótico — patrón gratis
- Body: exact Spanish paragraph from ANN-047; Continue: Ver el patrón gratis -> https://cozyloops.site/posts/crochet-black-lace-mesh-crop-top/ ; labels ES mesh.
- Verify live, then STOP and wait for Apple. Idempotency: no duplicate Bridge; if already published, report existing URL only.
