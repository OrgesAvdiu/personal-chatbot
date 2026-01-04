from rest_framework import serializers
from .models import Conversation


class ConversationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Conversation
        fields = ['id', 'user_message', 'bot_response', 'created_at']
        read_only_fields = ['id', 'bot_response', 'created_at']


class ChatMessageSerializer(serializers.Serializer):
    message = serializers.CharField()
