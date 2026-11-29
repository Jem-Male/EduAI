from ai.client import openai_client as cl
from django.conf import settings
from ai.curseAI.schemas import ReturnQuizSchema, QuizListSchema 

instructions =f"""
Create a quiz with 4 answer options, 
one of which is correct. You may 
use the material from the courses 
you were sent to create the quiz. 
Provide your answer strictly in 
the following format, as a list of 4 quiz items:
{ReturnQuizSchema}
"""

def create_quiz(cache) -> tuple[QuizListSchema, str]:
    response = cl.chat.completions.create(
        model=settings.AI_MODEL_MEDIUM,
        messages=[
            {"role": "system", "content": instructions},
            *cache
        ]
    )

    result = response.choices[0].message.content
    return QuizListSchema.model_validate_json(result), result #type: ignore