from ai.curseAI.lessonAI import create_lesson
from ai.curseAI.planAI import create_plan
from ai.curseAI.quizAI import create_quiz
from ai.curseAI.taskAI import create_task


def create_curse(theme: str):
    cache = []
    try:
        plan = create_plan(theme)
        print(plan[0])
        cache.append({"role": "assistant", "content": plan[1]})
        lessons = []
        for les in plan[0].lessons:
            lesson = create_lesson(les)
            print(lesson[0])
            cache.append({"role": "assistant", "content": lesson[1]})
            lessons.append(lesson[0])
        quiz = create_quiz(cache)
        print(quiz[0])
        task = create_task(cache)
        print(task)
        
        return {
            "plan": plan[1],
            "lessons": lessons,
            "quiz": quiz[1],
            "task": task[1]
        }
        
    except Exception as e:
        raise e