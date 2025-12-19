#!/bin/bash

# اختبار Class Diagram API Endpoint
# تأكد من تشغيل Django server أولاً: python manage.py runserver

echo "اختبار Class Diagram API Endpoint"
echo "=================================="

# استبدل هذا المعرف بمعرف نتيجة تحليل حقيقية من قاعدة البيانات
ANALYSIS_RESULT_ID="507f1f77bcf86cd799439011"

echo "اختبار الـ endpoint: GET /api/analysis/analysis-results/${ANALYSIS_RESULT_ID}/class_diagram/"
echo ""

# اختبار الـ endpoint
response=$(curl -s -w "\nHTTP_STATUS:%{http_code}" "http://127.0.0.1:8000/api/analysis/analysis-results/${ANALYSIS_RESULT_ID}/class_diagram/")

# فصل الـ response عن status code
http_status=$(echo "$response" | grep "HTTP_STATUS:" | cut -d: -f2)
body=$(echo "$response" | sed '/HTTP_STATUS:/d')

echo "HTTP Status: $http_status"
echo ""

if [ "$http_status" -eq 200 ]; then
    echo "✅ SUCCESS: الـ endpoint يعمل بشكل صحيح!"
    echo "البيانات المُرجعة:"
    echo "$body" | python -m json.tool
elif [ "$http_status" -eq 404 ]; then
    echo "❌ النتيجة غير موجودة (ID غير صحيح)"
    echo "تأكد من أن معرف النتيجة موجود في قاعدة البيانات"
else
    echo "❌ خطأ في الـ API"
    echo "Response: $body"
fi

echo ""
echo "=================================="
echo "اختبار انتهى"
