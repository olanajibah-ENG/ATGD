# This will make sure the app is always imported when
# Django starts so that shared_task will use this app.
from Ai_project.celery_app import app as celery_app

__all__ = ('celery_app',)
