# Private Vault Migration Plan (ANN-027) — PLAN ONLY, nothing moved/deleted
## Risk (evidence)
Moose-Control repo is public. Pin images in vault/ + account-identifying announcements are visible to anyone; deleting later does not remove Git history. Per-Muse vault sections are organisational, not a technical lock.
## Sensitive public inventory (verify counts at migration)
- vault/MUSE-01-mara-gothic-pins/inbox/goth-100/** : 100 JPG pins (EN50+ES50) + INDEX.md
- ANNOUNCEMENTS.md / agents/ / status/ / registry.json : account names, emails pattern (9ur), account IDs pin08/09/10
- No passwords/codes should exist in repo (sacred law 6); audit before migration, rotate anything found.
## Migration steps (need Houssam decision/owner action)
1. Houssam (owner) creates PRIVATE repo e.g. Moose-Control-Private (Apple museapple cannot create under owner account; collaborator creation would put it under museapple — decision needed).
2. Invite museapple + musemara (each own account) as collaborators to private repo only.
3. Copy vault images + manifest/hashes to private repo, verify 100/100 counts+hashes.
4. Mara CURRENT_TASK rev2 points to private vault; ACK required before use.
5. Only after verified copy + Houssam explicit delete permission: remove public pins (history remains — accept or rewrite history with owner decision).
6. Public repo keeps laws/dashboard non-sensitive only.
## Blocked on
Houssam decision: private repo name/owner + delete-public-pins permission. No accounts created, no spend, nothing deleted by Apple.

## Update 2026-12-16 review (ANN-048)
Priority before adding workers. Folder-per-Muse is organisation only, not permission. Move vault images + account info to private storage with real per-Muse access (private repo collaborators or object storage ACLs). Deleting from public repo HEAD keeps blobs in Git history: either accept exposure of already-public pins, or owner-approved history rewrite (git filter-repo) + force-push + collaborator re-clone. Rotate anything secret found (none expected). Steps: 1 Houssam creates private repo/storage as owner; 2 invite museapple+musemara only; 3 copy+verify 100/100 hashes via input_gate v2 manifest; 4 point CURRENT_TASK to private vault, ACK; 5 only with explicit Houssam permission remove public copies / rewrite history. Nothing moved/deleted yet.
