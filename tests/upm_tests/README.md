# UPM Tests

هذا المجلد يحتوي على اختبارات نظام UPM (Unified Project Management).

## الملفات

### test_upm_django.py
اختبارات Django الأساسية لتطبيق UPM.

## كيفية التشغيل

```bash
# من مجلد UPM_Project
python manage.py test

# أو مباشرة
python test_upm_django.py
```

## المتطلبات

- Django framework
- إعدادات قاعدة البيانات الصحيحة
- Models و Serializers محددة
