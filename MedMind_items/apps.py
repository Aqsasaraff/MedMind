import os
from django.apps import AppConfig

class MedmindItemsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'MedMind_items'

    def ready(self):
        if os.environ.get('RUN_MAIN') == 'true': 
            print("Starting reminder thread...")
            from MedMind_items.management.commands.sendreminders import start_reminder_thread
            start_reminder_thread()

