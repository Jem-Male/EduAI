from celery import shared_task
from ai.curseAI.create import create_curse
from curses.
import json


@shared_task
def task_create_curse(theme: str):
    curses = create_curse(theme)
    return curses