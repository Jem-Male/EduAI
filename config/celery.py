import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')

app = Celery('banana')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()