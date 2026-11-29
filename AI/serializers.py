from rest_framework import serializers

from .models import AiInstruction

LANGUAGES = [
    ("RU_ru", "Russian"),
    ("KK_kz", "Kazakh"),
    ("EN_us", "English"),
    ("ZH_cn", "Chinese"),
    ("DE_de", "German"),
    ("TR_tr", "Turkish"),
    ("FR_fr", "French"),
    ("ES_es", "Spanish"),
    ("AR_sa", "Arabic"),
    ("KO_kr", "Korean"),
    ("JA_jp", "Japanese"),
    ("UZ_uz", "Uzbek"),
    ("KY_kg", "Kyrgyz"),
]


class InstructionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AiInstruction
        fields = ['__all__']


class MessageSerializer(serializers.Serializer):
    message = serializers.CharField()
    language = serializers.ChoiceField(choices=LANGUAGES)