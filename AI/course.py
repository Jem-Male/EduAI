from ai.curseAI.schemas import (
    CursePlanSchema,
    LessonSchema,
    TaskSchema,
    QuizListSchema
)
from courses.models import (
    Course, 
    Lesson,
    Task,
    Quiz,
    QuizOption
)

class SaveCourse():
    @classmethod
    def save_course(cls, plan: CursePlanSchema, user) -> Course:
        return Course.objects.create(
            title=plan.title,
            description=plan.description,
            creator=user,
            ai_course=True
        )

    @classmethod
    def save_lesson(cls, plan: LessonSchema, course: Course) -> Lesson:
        return Lesson.objects.create(
            course=course,
            title=plan.title,
            description=plan.description
        )
    
    @classmethod
    def save_task(cls, plan: TaskSchema, course: Course) -> Task:
        return Task.objects.create(
            course=course,
            title=plan.title,
            question_text=plan.question_text
        )
    
    @classmethod
    def save_quiz(cls, plan: QuizListSchema, course: Course) -> list[tuple[Quiz, list]]:
        saved_quizzes = []
        for quiz in plan.quizzes:
            quiz_db = Quiz.objects.create(
                course=course,
                question_text=quiz.options_test
            )
            quizs = []
            for qui in quiz.quiz_options:
                quiz_options = QuizOption.objects.create(
                    quiz=quiz_db,
                    options_test=qui.question_text,
                    is_correct=qui.is_correct,
                    feedback=qui.feedback
                )
                quizs.append(quiz_options)
            saved_quizzes.append((quiz_db, quizs))

        return saved_quizzes