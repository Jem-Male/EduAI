from django.conf import settings
from .client import openai_client as cl
from.models import AiInstruction

class AI:
    @classmethod
    def get_chat_response(cls, prompt: str, system_instruction: str | None = None) -> str:
        msg = []
        if system_instruction:
            msg.append({"role": "system", "content": system_instruction})
        msg.append({"role": "user", "content": prompt})

        response = cl.chat.completions.create(
            model=settings.AI_MODEL_MEDIUM,
            messages=msg,
        )
        return response.choices[0].message.content


    @classmethod
    def chat_with_instruction(cls, prompt: str, instruction_slug: str) -> str:
        """Create a chat to the instructions
        from saved DB"""
        instruction = AiInstruction.objects.get(slug=instruction_slug)
        return cls.get_chat_response(prompt, instruction.instruction)