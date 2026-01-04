from django.db import models
from pgvector.django import VectorField


class Document(models.Model):
    """Stores document chunks with their embeddings for semantic search"""
    content = models.TextField()
    embedding = VectorField(dimensions=1536)  # OpenAI embedding dimension
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        return f"Document: {self.content[:50]}..."


class Conversation(models.Model):
    """Stores chat conversations"""
    user_message = models.TextField()
    bot_response = models.TextField()
    context_used = models.TextField(blank=True, null=True)
    user_message_embedding = VectorField(dimensions=1536, null=True, blank=True)
    bot_response_embedding = VectorField(dimensions=1536, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Conversation at {self.created_at}"
