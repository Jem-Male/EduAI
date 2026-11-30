from ai.client import openai_client as cl
from django.conf import settings
from ai.curseAI.schemas import ReturnQuizSchema, QuizListSchema 

instructions =rf"""
Create a quiz with 4 answer options, 
one of which is correct. You may 
use the material from the courses 
you were sent to create the quiz. 
Provide your answer strictly in 
the following format, as a list of 4 quiz items:
{ReturnQuizSchema}

Respond strictly in this format!
RESPOND STRICTLY IN VALID JSON FORMAT.
Generation rules:
1. Return ONLY a single, valid JSON object containing the populated data.
2. DO NOT include a JSON schema description (do not use keys such 
as "properties", "type", "required", etc.).
3. DO NOT wrap the response in Markdown blocks (no ```json or ```).
4. DO NOT add any text, comments, greetings, or characters before 
the opening brace {{ or after the closing brace }}.
5. All double quotes within text values ​​must be escaped using a backslash (\").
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