from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import MessageSerializer
from rest_framework.permissions import IsAuthenticated
from users.models import User

from .chat import AI
from .service import Service

class AiAPIView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        return Response({
            "POST": {
                "message": 'input message',
                "language": "RU_ru",
                "available languages": [
                    "RU_ru", "KK_kz", "EN_us", "ZH_cn", "DE_de",
                    "TR_tr", "FR_fr", "ES_es", "AR_sa", "KO_kr", 
                    "JA_jp", "UZ_uz", "KY_kg"
                ]
            }
        })
    
    def post(self, request):
        serializer = MessageSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        response = Service.chat(f"message: {data['message']}, language: {data['language']}", request.user) #  type: ignore
        if isinstance(response, Response):
            return response
        return Response(response)