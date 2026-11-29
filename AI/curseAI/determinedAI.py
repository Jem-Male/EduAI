from django.conf import settings
from ai.client import openai_client as cl
from ai.curseAI.schemas import DeterminedSchema


instructions = """
"""

def check_determined(content: str) -> tuple[DeterminedSchema, str]:
    response = cl.chat.completions.create(
        model=settings.AI_MODEL_LIGHT,
        messages=[
            {"role": "system", "content": instructions},
            {"role": "user", "content": content},
        ]
    )
    
    result = response.choices[0].message.content
    return DeterminedSchema.model_validate_json(result), result #type: ignore