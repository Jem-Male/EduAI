from celery import shared_task
from ai.curseAI.create import create_curse
from users.models import User

@shared_task
def task_create_curse(theme: str, user_id):
    user = User.objects.get(id=user_id)
    curses = create_curse(theme, user)
    return curses