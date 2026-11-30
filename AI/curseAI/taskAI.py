from ai.client import openai_client as cl
from django.conf import settings
from ai.curseAI.schemas import ReturnSchemaTask, TaskSchema

instructions =rf"""
Create a question based on the course materials 
that were sent to you.
Choose the most important topic 
and formulate a question about it. 
Provide your answer strictly in
the following format:
{ReturnSchemaTask}

Respond strictly in this format!
RESPOND STRICTLY IN VALID JSON FORMAT.
Generation rules:
1. Return ONLY a single, valid JSON object containing the populated data.
2. DO NOT include a JSON schema description (do not use keys such as "properties", "type", "required", etc.).
3. DO NOT wrap the response in Markdown blocks (no ```json or ```).
4. DO NOT add any text, comments, greetings, or characters before the opening brace {{ or after the closing brace }}.
5. All double quotes within text values ​​must be escaped using a backslash (\").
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