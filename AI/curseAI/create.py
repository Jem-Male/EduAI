from ai.curseAI.lessonAI import create_lesson
from ai.curseAI.planAI import create_plan
from ai.curseAI.quizAI import create_quiz
from ai.curseAI.taskAI import create_task
from ai.course import SaveCourse
from users.models import User


def create_curse(theme: str, user: User):
    cache = []
    try:
        plan = create_plan(theme)
        print(plan[0])
        cache.append({"role": "assistant", "content": plan[1]})
        curse = SaveCourse.save_course(plan[0], user)
        lessons = []
        for les in plan[0].lessons:
            lesson = create_lesson(les)
            print(lesson[0])
            cache.append({"role": "assistant", "content": lesson[1]})
            SaveCourse.save_lesson(lesson[0], curse)
            lessons.append(lesson[0].model_dump())
        quiz = create_quiz(cache)
        print(quiz[0])
        SaveCourse.save_quiz(quiz[0], curse)
        task = create_task(cache)
        SaveCourse.save_task(task[0], curse)
        print(task)
        
        return {
            "plan": plan[0].model_dump(),
            "lessons": lessons,
            "quiz": quiz[0].model_dump(),
            "task": task[0].model_dump()
        }
        
    except Exception as e:
        raise e