# Moose Control — Backup / النسخ الاحتياطي

## شنو كيتحفظ
REGISTRY.md, registry.json, SCORECARD.md, PIN_VAULT.md, ERROR_ALERTS.md, TRAINING.md,
agents/, tasks/, scorecards/, alerts/, training/, vault/*/published-log + README (بلا صور pins — كتحذف بعد النشر أصلاً).
ممنوع فالنسخ: كلمات سر، أسرار، tokens. ما كاينينش فالسجل أصلاً.

## الإيقاع
- نسخة يومية مؤرخة فـ`backups/YYYY-MM-DD/` قبل تقرير نهاية النهار.
- نسخة قبل أي تغيير كبير (Muse جديد، تغيير حسابات، تغيير قواعد).
- الاحتفاظ بآخر 14 نسخة يومية + نسخة نهاية كل شهر. القديم يتحذف غير بإذن Houssam.
- الهدف: إلا ضاع/تخرب السجل، نرجعو لآخر نسخة بلا ما نضيعو حالة المهام والحسابات.

## كيفاش
`bash backups/backup.sh` — كينسخ الملفات أعلاه لمجلد مؤرخ وكيتحقق أن registry.json سليم.
الرفع لـGitHub Moose-Control كيبقى الهدف من بعد ما تتوفر صلاحية الكتابة (403 حالياً)؛ حتى لداك الوقت النسخ المحلية هي الحماية.
