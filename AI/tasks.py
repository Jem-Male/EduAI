from celery import shared_task
from ai.curseAI.create import create_curse
from ai.reds import R
import json

@shared_task
def task_create_curse(theme: str):
    curses = create_curse(theme)
    R.course_cache(json.dumps(curses, ensure_ascii=False))
    return curses