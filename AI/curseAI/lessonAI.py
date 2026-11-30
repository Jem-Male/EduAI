from ai.client import openai_client as cl
from django.conf import settings
from ai.curseAI.schemas import ReturnSchemaLesson, LessonSchema, LessonPlanSchema

instructions =rf"""
You have been provided with a topic and an outline to use for creating a lesson.
The response should be in the following format:
{ReturnSchemaLesson}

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

def create_lesson(input_theme: LessonPlanSchema) -> tuple[LessonSchema, str]:
    content = f"""
    name: {input_theme.lesson_name}
    plan: {input_theme.lesson_plan}
    """
    response = cl.chat.completions.create(
        model=settings.AI_MODEL_MEDIUM,
        messages=[
            {"role": "system", "content": instructions},
            {"role": "user", "content": content},
        ]
    )
    result = response.choices[0].message.content
    return LessonSchema.model_validate_json(result), result #type: ignore