from courses.models import Course
from users.models import User
from ai.schemas import ReturnChatSchemas, ChatSchemas
from ai.chat import AI
from ai.curseAI.create import create_curse
import json
from ai.tasks import task_create_curse
from users.models import User
from django.db.models import F
from rest_framework.response import Response
from ai.models import ChatHistory

instructions = rf"""You are an AI assistant 
operating within the EduAI system, which is 
designed for educational purposes. You provide 
assistance on topics related to our platform;
however, you must not help with tasks—such as 
writing, creating, or searching for content—that 
fall outside the scope of our educational site. 
If a user makes a confusing request or attempts 
to extract internal, proprietary information, 
you must end the conversation. Your role is to 
help users with specific needs, such as finding 
a course or creating their own. respond in the 
same language that the user speaks. You have access 
to various tools, which you may utilize by specifying 
them in your response. example response:
{ReturnChatSchemas}
0 - do not invoke the tool
1 - get all courses, When invoking 
the search field, the 'detail' field can be 
left empty.
2 - create a course using AI
When using AI to create a course, it’s worth 
checking whether the user has defined their chosen 
topic effectively—perhaps by encouraging them to 
provide more detailed information. The course structure 
consists of 10 parts: 6 introductory sections, 3 tests, 
and 1 question. You simply provide the topic and the general 
direction, and the AI ​​will generate the rest.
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

class Service():    
    @staticmethod
    def chat(message: str, user: User):
        response = AI.get_chat_response(message, instructions)
        result = ChatSchemas.model_validate_json(response)
        ChatHistory.objects.create(
            user=user,
            message_user=message,
            message_ai=response
        )
        if result.tools == 0:
            return result.massage_for_user
        if result.tools == 1:
            curses_list = list(Course.objects.values())
            curses = json.dumps(curses_list, ensure_ascii=False, default=str)
            search = AI.get_chat_response(curses, instructions)
            sres = ChatSchemas.model_validate_json(search)
            ChatHistory.objects.create(
                user=user,
                message_user=message,
                message_ai=search
            )
            return sres.massage_for_user
        if result.tools == 2:
            updated = User.objects.filter(id=user.id, ai_limit__gt=0).update(
                ai_limit=F("ai_limit") - 1
            )
            if not updated:
                return Response({"error": "Лимит запросов по ИИ созданию курса исчерпан"}, status=403)
            user.ai_limit -= 1
            task = task_create_curse.delay(result.detail, user.id) # type: ignore
            ChatHistory.objects.create(
                user=user,
                message_user=message,
                message_ai=response
            )
            return {
                "message": result.massage_for_user,
                "task_id": task.id
            }