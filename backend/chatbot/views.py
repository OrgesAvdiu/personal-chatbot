from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Conversation
from .serializers import ConversationSerializer, ChatMessageSerializer
from .services import ChatService, EmbeddingService
import os
from pathlib import Path


class ChatView(APIView):
    """Handle chat messages"""
    
    def post(self, request):
        serializer = ChatMessageSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        user_message = serializer.validated_data['message']
        
        try:
            chat_service = ChatService()
            bot_response, context = chat_service.get_response(user_message)
            
            # Generate embeddings for conversation
            embedding_service = EmbeddingService()
            user_embedding = embedding_service.generate_embedding(user_message)
            bot_embedding = embedding_service.generate_embedding(bot_response)
            
            # Save conversation with embeddings
            conversation = Conversation.objects.create(
                user_message=user_message,
                bot_response=bot_response,
                context_used=context,
                user_message_embedding=user_embedding,
                bot_response_embedding=bot_embedding
            )
            
            return Response({
                'message': bot_response,
                'conversation_id': conversation.id
            })
            
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class ConversationHistoryView(APIView):
    """Get conversation history"""
    
    def get(self, request):
        conversations = Conversation.objects.all()[:20]  # Last 20 conversations
        serializer = ConversationSerializer(conversations, many=True)
        return Response(serializer.data)


class InitializeDataView(APIView):
    """Initialize the database with personal information embeddings"""
    
    def post(self, request):
        try:
            # Path to personal_info.txt
            base_dir = Path(__file__).resolve().parent.parent.parent
            file_path = base_dir / 'personal_info.txt'
            
            if not file_path.exists():
                return Response(
                    {'error': 'personal_info.txt not found'},
                    status=status.HTTP_404_NOT_FOUND
                )
            
            # Clear existing documents
            from .models import Document
            Document.objects.all().delete()
            
            # Generate and store embeddings
            embedding_service = EmbeddingService()
            documents_created = embedding_service.store_document_embeddings(str(file_path))
            
            return Response({
                'message': 'Data initialized successfully',
                'documents_created': documents_created
            })
            
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
