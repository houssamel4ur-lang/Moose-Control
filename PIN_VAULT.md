# Moose Control — Pin Vault / خزنة البينات

Owner: Houssam El Ouardy · Leader: Apple (MUSE-00)

## Numbered identity — كل Muse عندو هوية ورقم
- Every Muse gets a permanent number + identity: `MUSE-XX` + name + niche.
  - MUSE-00 — Apple — Leader/coordinator (all niches, assigns + quality)
  - MUSE-01 — Mara — Gothic Pins — Gothic crochet (pin08/pin09/pin10)
  - Next Muse = MUSE-02, then MUSE-03, ... Numbers are never reused or renumbered.
- Same role for every specialist Muse; only niche + assigned Pinterest accounts differ.

## Vault sections — كل واحد يدخل غير لقسمو
```
vault/
  MUSE-01-mara-gothic-pins/
    inbox/          <- Apple/Houssam drop pin images + task inputs here
    working/        <- Mara moves pins she is actively working on here
    published-log/  <- metadata only after publish (no images kept)
  _template-MUSE-XX/  <- copy for each new Muse
```
- ACCESS RULE: each Muse may access ONLY his own section `vault/MUSE-XX-<his-name>/`.
  Never open, take, move or delete pins from another Muse's section.
- Only Apple (MUSE-00) and Houssam may access all sections (assign, audit, fix).
- A pin belongs to exactly one Muse. No duplicate pin in two sections.
  Before assigning, Apple checks the registry/scorecard so the same pin is never given twice.

## Workflow — الخدمة
1. We (Houssam/Apple) produce the pins (quality stays with us) and drop pin image + article link + account/board/schedule into that Muse's `inbox/`.
2. Muse takes pins ONLY from his own `inbox/`, moves active ones to `working/`.
3. Muse creates the Bridge post on his own Blog, then publishes/schedules the pin on the correct one of his Pinterest accounts (Houssam PC/browser only), linking to the Bridge.
4. Muse verifies live/scheduled separately and reports evidence (Pinterest URL / scheduled date+time, Bridge URL).
5. DELETE AFTER PUBLISH (per pin, immediate): after finishing/publishing/scheduling EACH pin and verifying with evidence, Muse FIRST logs metadata in `published-log/`, THEN deletes that pin's image file from the vault (`working/`/`inbox/`) to save space — do not wait for the batch. This standing rule from Houssam covers vault pin files only.
   - Never delete before verified publish/schedule. If blocked/failed, keep the file and report BLOCKED.
   - Before deleting, write one line in `published-log/` (metadata only, no image): date, pin ID, account, board, Bridge URL, Pinterest URL or scheduled time, file name deleted. This log is the proof and prevents re-assigning/re-publishing the same pin.
   - This does NOT authorize deleting published pins, Bridges, posts or anything outside the vault. Deletion elsewhere still needs its own explicit "delete / حيد".
6. Daily report includes vault state: inbox count, working count, published+deleted today, blocked pins kept.

## Adding a new Muse
1. Assign next number MUSE-XX + name + niche in REGISTRY.md / registry.json.
2. Copy `vault/_template-MUSE-XX/` to `vault/MUSE-XX-<name>/` with inbox/working/published-log.
3. Record his 10 Pinterest accounts, Blog, email (address only, never password).
4. Give him the prompt with his number/identity and his vault section path only.
