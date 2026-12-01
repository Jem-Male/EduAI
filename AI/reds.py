from redis import Redis
from django.conf import settings
# from users.models import User
import uuid
import json
from ai.curseAI.schemas import CursePlanSchema

r = Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    db=settings.REDIS_DB,
    decode_responses=True
)


class R():
    @staticmethod
    def chat_cache(chat_id: int, user_id: int, role: str, chat_name: str, content: str):
        if not chat_id:
            chat_id = int(uuid.uuid4())
        cache = r.exists(f"chats:{user_id}")
        if not cache:
            data = {
                "chat_id": chat_id,
                "chat_name": chat_name,
                "messages": []
            }
            r.set(f"chats:{user_id}", json.dumps(data, ensure_ascii=False))

        cache = r.get(f"chats:{user_id}")
        data = json.loads(cache) # type: ignore
        data["messages"].append({"role": role, "content": content})
        r.set(f"chats:{user_id}", json.dumps(data, ensure_ascii=False))
        return True
    
    @staticmethod
    def course_cache(curse):
        id = str(uuid.uuid4())
        res = r.set(f"curse:{id}", curse) 
        return {"id": id, "result": res}