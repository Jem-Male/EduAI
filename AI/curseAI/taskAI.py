from ai.client import openai_client as cl
from django.conf import settings
from ai.curseAI.schemas import ReturnSchemaTask, TaskSchema

instructions =f"""
Create a question based on the course materials 
that were sent to you.
Choose the most important topic 
and formulate a question about it. 
Provide your answer strictly in
the following format:
{ReturnSchemaTask}
"""

def create_task(cache) -> tuple[TaskSchema, str]:
    response = cl.chat.completions.create(
        model=settings.AI_MODEL_MEDIUM,
        messages=[
            {"role": "system", "content": instructions},
            *cache
        ]
    )

    result = response.choices[0].message.content
    return [TaskSchema.model_validate_json(result), result] #type: ignore