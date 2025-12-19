from .celery_app import app as celery_app # <<< أضف هذا السطر

# هذا السطر يجعل celery_app متاحاً عند استيراد مشروعك
__all__ = ('celery_app',)