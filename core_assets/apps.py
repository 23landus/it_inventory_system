from django.apps import AppConfig


class CoreAssetsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core_assets'

    def ready(self):
        # Explicitly import the automated signal file when the local server boots up
        import core_assets.signals
