# مشروع تحليل الكود الذكي (AI Code Analysis)

مشروع شامل لتحليل الكود باستخدام الذكاء الاصطناعي، يدعم عدة لغات برمجة ويوفر تحليلات متعمقة ومخططات فئات تفاعلية.

## 📋 الميزات الرئيسية

- ✅ **دعم متعدد اللغات**: Python, Java, وغيرها
- ✅ **تحليل دلالي متقدم**: كشف الأخطاء والمشاكل المحتملة
- ✅ **مخططات الفئات**: عرض علاقات الوراثة والتركيب
- ✅ **REST API**: واجهات برمجية شاملة
- ✅ **واجهة أمامية**: تطبيق React تفاعلي
- ✅ **قاعدة بيانات**: MongoDB لتخزين النتائج
- ✅ **معالجة خلفية**: Celery للمهام الثقيلة

## 🏗️ هيكل المشروع

```
├── Ai_project/              # مشروع Django الرئيسي
│   ├── core_ai/            # تطبيق AI Core
│   ├── Ai_project/         # إعدادات Django
│   └── manage.py
├── UPM_Project/            # مشروع UPM (إدارة المشاريع)
├── FrontEnd/               # واجهة React
├── nginx/                  # إعدادات Nginx
├── tests/                  # ملفات الاختبارات
└── docker-compose.yml      # إعدادات Docker
```

## 🚀 التثبيت والتشغيل

### متطلبات النظام
- Python 3.8+
- Node.js 16+
- Docker & Docker Compose
- MongoDB
- Redis

### 1. تثبيت المتطلبات
```bash
# Python dependencies
cd Ai_project
pip install -r requirements.txt

# Frontend dependencies
cd ../FrontEnd
npm install
```

### 2. تشغيل قواعد البيانات
```bash
docker-compose up -d mongodb redis
```

### 3. تشغيل الخادم
```bash
# Backend
cd Ai_project
python manage.py runserver

# Frontend (terminal آخر)
cd FrontEnd
npm run dev
```

## 📚 الاستخدام

### API Endpoints

#### إنشاء ملف كود للتحليل
```bash
POST /api/analysis/codefiles/
{
  "filename": "example.java",
  "file_type": "java",
  "content": "public class Example { ... }"
}
```

#### الحصول على نتائج التحليل
```bash
GET /api/analysis/analysis-results/
```

#### الحصول على مخطط الفئات
```bash
GET /api/analysis/analysis-results/{id}/class_diagram/
```

## 🧪 الاختبارات

```bash
# تشغيل جميع الاختبارات
python -m pytest tests/

# اختبارات AI
python -m pytest tests/ai_tests/

# اختبارات API
python -m pytest tests/api_tests/
```

## 📁 تنظيم الملفات

### مجلد tests/
```
tests/
├── ai_tests/           # اختبارات معالجات اللغات
├── api_tests/          # اختبارات API
├── upm_tests/          # اختبارات UPM
├── integration_tests/  # اختبارات التكامل
├── data/               # ملفات البيانات للاختبار
└── utils/              # أدوات مساعدة
```

### مجلد Ai_project/
```
Ai_project/
├── core_ai/                    # تطبيق AI Core
│   ├── language_processors/   # معالجات اللغات
│   ├── models.py              # نماذج البيانات
│   ├── views.py               # API views
│   └── tests/                 # اختبارات محلية
├── Ai_project/                # إعدادات Django
└── manage.py
```

## 🔧 التطوير

### إضافة لغة برمجة جديدة
1. أنشئ processor في `core_ai/language_processors/`
2. ورث من `ILanguageProcessorStrategy`
3. أضف إلى `processor_map` في `analyze_code.py`

### إضافة API endpoint جديد
1. أضف view في `core_ai/views.py`
2. أضف URL pattern في `core_ai/urls.py`
3. أضف serializer في `core_ai/serializers.py`

## 📊 الميزات المتقدمة

### تحليل الكود
- **استخراج الخصائص**: عدد الأسطر، الطرق، المتغيرات
- **تحليل التبعيات**: استخراج imports والتبعيات
- **التحليل الدلالي**: كشف الأخطاء المحتملة

### مخططات الفئات
- **علاقات الوراثة**: extends/implements
- **علاقات التركيب**: has-a relationships
- **علاقات الربط**: use relationships

## 🤝 المساهمة

1. Fork المشروع
2. أنشئ branch جديد (`git checkout -b feature/AmazingFeature`)
3. Commit التغييرات (`git commit -m 'Add some AmazingFeature'`)
4. Push للbranch (`git push origin feature/AmazingFeature`)
5. افتح Pull Request

## 📝 الترخيص

هذا المشروع مرخص تحت رخصة MIT - راجع ملف [LICENSE](LICENSE) للتفاصيل.

## 👥 المطورون

- فريق تطوير AI Code Analysis

## 📞 الدعم

للحصول على المساعدة أو الإبلاغ عن مشاكل:
- افتح Issue في GitHub
- راجع التوثيق في `docs/`
- تحقق من الـ logs في `logs/`
=======
# ATGD

