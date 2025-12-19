# Tests Directory

هذا المجلد يحتوي على جميع ملفات الاختبارات المُنظمة حسب النوع والغرض.

## هيكل المجلدات

```
tests/
├── ai_tests/          # اختبارات الذكاء الاصطناعي والمعالجات اللغوية
├── api_tests/         # اختبارات API endpoints
├── upm_tests/         # اختبارات نظام UPM
├── integration_tests/ # اختبارات التكامل
├── data/              # ملفات البيانات للاختبارات
├── utils/             # أدوات مساعدة للاختبارات
└── README.md          # هذا الملف
```

## كيفية تشغيل الاختبارات

### اختبارات AI (معالجات اللغات)
```bash
cd tests/ai_tests
python test_java_processor.py
python test_java_processor_ai_project.py
```

### اختبارات API
```bash
cd tests/api_tests
python test_api.py
python test_api_simple.py
```

### اختبارات UPM
```bash
cd tests/upm_tests
python test_upm_django.py
```

### اختبارات التكامل
```bash
cd tests/integration_tests
python simple_final_test.py
python test_api_simple.py
```

## ملاحظات مهمة

- تأكد من تشغيل Django server قبل تشغيل اختبارات API
- بعض الاختبارات تحتاج ملفات بيانات من مجلد `data/`
- استخدم virtual environment لعزل dependencies