# Class Diagram API Documentation

## نظرة عامة
تم إنشاء endpoint منفصل للحصول على بيانات Class Diagram فقط، مما يسمح للواجهة الأمامية بتحميل البيانات بكفاءة أكبر.

## الـ Endpoint الجديد

### GET `/api/analysis/analysis-results/{id}/class_diagram/`

**الوصف:** يُرجع بيانات Class Diagram فقط لنتيجة تحليل محددة.

**المعاملات:**
- `id`: معرف نتيجة التحليل (ObjectId من MongoDB)

**مثال على الاستخدام:**

```bash
curl -X GET "http://127.0.0.1:8000/api/analysis/analysis-results/507f1f77bcf86cd799439011/class_diagram/"
```

**نموذج الاستجابة:**

```json
{
  "class_diagram_data": {
    "classes": [
      {
        "name": "Car",
        "methods": ["drive"],
        "attributes": [
          {
            "name": "model",
            "type": "String",
            "visibility": "private"
          },
          {
            "name": "engine",
            "type": "Engine",
            "visibility": "private"
          }
        ],
        "associations": [
          {
            "target_class": "Engine",
            "type": "Composition",
            "attribute": "engine"
          }
        ],
        "inherits": null
      }
    ]
  }
}
```

## أنواع العلاقات المدعومة

### 1. Composition (تركيب)
```json
{
  "target_class": "Engine",
  "type": "Composition",
  "attribute": "engine"
}
```

### 2. Association (ربط)
```json
{
  "target_class": "User",
  "type": "Association",
  "attribute": "owner"
}
```

### 3. Inheritance (وراثة)
```json
"inherits": "Vehicle"
```

## كيفية استخدام الـ API في الواجهة الأمامية

### JavaScript (Fetch API)
```javascript
async function loadClassDiagram(analysisResultId) {
  try {
    const response = await fetch(`/api/analysis/analysis-results/${analysisResultId}/class_diagram/`);
    const data = await response.json();

    if (response.ok) {
      const classes = data.class_diagram_data.classes;
      // رسم Class Diagram باستخدام classes
      drawClassDiagram(classes);
    } else {
      console.error('Error loading class diagram:', data);
    }
  } catch (error) {
    console.error('Network error:', error);
  }
}
```

### Python (Requests)
```python
import requests

def get_class_diagram(analysis_result_id):
    url = f"http://127.0.0.1:8000/api/analysis/analysis-results/{analysis_result_id}/class_diagram/"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        classes = data['class_diagram_data']['classes']
        return classes
    else:
        print(f"Error: {response.status_code}")
        return None
```

## فوائد الفصل

1. **تحسين الأداء:** تحميل بيانات أقل عند الحاجة للـ diagram فقط
2. **استقلالية البيانات:** كل نوع من البيانات له endpoint منفصل
3. **سهولة الصيانة:** تحديث logic كل نوع من البيانات بشكل مستقل
4. **تحسين تجربة المستخدم:** تحميل أسرع للواجهة

## ملاحظات مهمة

- تأكد من تشغيل Django server: `python manage.py runserver`
- الـ endpoint يدعم GET method فقط
- في حالة عدم وجود بيانات، يُرجع `{"classes": []}`
