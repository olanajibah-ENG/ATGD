# API Tests

هذا المجلد يحتوي على اختبارات API endpoints والخدمات.

## الملفات

### test_api.py
اختبار شامل لـ API endpoints يشمل:
- إرسال كود Python عبر JSON
- رفع ملفات Python
- إرسال كود Java عبر JSON
- التحقق من نتائج التحليل
- اختبار class diagram generation

### test_api_simple.py
اختبار مبسط للـ API endpoints الأساسية.

## كيفية التشغيل

```bash
# تأكد من تشغيل Django server أولاً
python manage.py runserver

# ثم شغل الاختبارات
python test_api.py
python test_api_simple.py
```

## المتطلبات

- Django server يعمل على localhost:8002
- مكتبة requests
- MongoDB متصلة
- Redis/Celery worker للتحليل الخلفي

## ملاحظات

- بعض الاختبارات تأخذ وقتاً للتنفيذ بسبب التحليل الخلفي
- تأكد من أن جميع الخدمات تعمل قبل التشغيل
