#!/usr/bin/env python3

import os
import sys
import django
from django.conf import settings
from django.urls import reverse
from django.test import RequestFactory

# إعداد Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Ai_project.settings')
sys.path.append('Ai_project')
django.setup()

from rest_framework.test import APIRequestFactory
from core_ai.views import AnalysisResultViewSet

def check_urls():
    print("فحص URLs المتاحة...")
    print("=" * 50)

    # إنشاء request factory
    factory = APIRequestFactory()

    # إنشاء view instance
    view = AnalysisResultViewSet()
    view.basename = 'analysis-result'

    # الحصول على جميع الـ actions المتاحة
    print("الـ actions المتاحة في AnalysisResultViewSet:")
    actions = view.get_extra_actions()
    for action in actions:
        print(f"  - {action.name}: {action.detail} (methods: {action.methods})")

    # محاولة الحصول على URL pattern
    print("\nمحاولة الحصول على URL patterns...")

    # محاولة استدعاء الـ method مباشرة
    request = factory.get('/api/analysis/analysis-results/507f1f77bcf86cd799439011/class_diagram/')

    try:
        response = view.class_diagram(request, pk='507f1f77bcf86cd799439011')
        print('✅ SUCCESS: Method is callable')
        print('Response status:', response.status_code)

        # طباعة البيانات المُرجعة
        if hasattr(response, 'data'):
            print('Response data keys:', list(response.data.keys()))
            if 'class_diagram_data' in response.data:
                classes_count = len(response.data['class_diagram_data'].get('classes', []))
                print(f'Number of classes in response: {classes_count}')

    except Exception as e:
        print('❌ ERROR calling method:', str(e))
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    check_urls()
