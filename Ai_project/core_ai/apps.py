from django.apps import AppConfig


class CoreAiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core_ai'

    def ready(self):
        
        from . import analyze_code  