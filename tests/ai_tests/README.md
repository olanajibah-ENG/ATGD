# AI Tests

هذا المجلد يحتوي على اختبارات معالجات اللغات والذكاء الاصطناعي.

## الملفات

### test_java_processor.py
اختبار أساسي لمعالج Java processor. يتحقق من:
- تهيئة المعالج
- تحليل كود Java
- استخراج الخصائص
- التحليل الدلالي
- إنشاء بيانات class diagram

### test_java_processor_ai_project.py
اختبار متقدم لمعالج Java processor من مشروع AI. يشمل:
- اختبار تهيئة معالج Java
- اختبار تحليل كود Java معقد
- التحقق من استخراج المعلومات الصحيحة

## كيفية التشغيل

```bash
# من مجلد tests/ai_tests
python test_java_processor.py
python test_java_processor_ai_project.py
```

## المتطلبات

- Python 3.8+
- مكتبات: tree-sitter, tree-sitter-java
- Django framework
- ملفات البيانات من مجلد `../data/`
