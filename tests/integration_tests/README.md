# Integration Tests

هذا المجلد يحتوي على اختبارات التكامل بين المكونات المختلفة.

## الملفات

### simple_final_test.py
اختبار تكامل مبسط للتحقق من عمل النظام ككل.

### test_api_simple.py
اختبار بسيط للتكامل مع API.

### test_composition.py
اختبار لعلاقات التركيب في النظام.

## كيفية التشغيل

```bash
python simple_final_test.py
python test_api_simple.py
python test_composition.py
```

## الغرض

هذه الاختبارات تتحقق من أن جميع مكونات النظام تعمل معاً بشكل صحيح:
- API endpoints
- Database operations
- File processing
- Analysis results
