from celery import shared_task
from ai.curseAI.create import create_curse

@shared_task
def task_create_curse(theme: str):
    return create_curse(theme)