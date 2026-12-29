# USDT Monitor Pro — Railway

## متطلبات التشغيل
- Python 3.11+
- متغيرات Railway المطلوبة: `TELEGRAM_BOT_TOKEN` و`TELEGRAM_CHAT_ID`.
- `BSC_RPC_URLS` اختياري؛ توجد مزودات عامة افتراضية.
- `DATA_DIR` اختياري؛ يفضّل ضبطه على `/data` بعد إضافة Railway Volume.

## النشر
اربط هذا المستودع بخدمة Worker في Railway. لا تضع أي أسرار داخل Git أو ملفات المشروع.

## ملاحظات تشغيل مهمة
- المشروع يراقب USDT على BNB Smart Chain.
- النسخة الحالية تستخدم HTTP polling بفاصل تقريبي قدره ثانيتان، وليست WebSocket؛ لذلك لا تضمن إشعاراً فورياً عند أول تأكيد.
- يطرح الكود 3 بلوكات من رأس السلسلة قبل الفحص ويجري backfill عند أول تشغيل.
- أضف Railway Volume على `/data` لحفظ حالة المراقبة والطابور بين عمليات إعادة التشغيل.
- يبدأ الرصد متوقفاً (PAUSED) حتى تضغط Start من لوحة Telegram.
