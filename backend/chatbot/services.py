import os
from openai import OpenAI
from django.conf import settings
from .models import Document
from pgvector.django import CosineDistance


class EmbeddingService:
    """Service for generating and searching embeddings"""
    
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        
    def generate_embedding(self, text):
        """Generate embedding for a given text"""
        response = self.client.embeddings.create(
            input=text,
            model="text-embedding-3-small"
        )
        return response.data[0].embedding
    
    def chunk_text(self, text, chunk_size=500, overlap=50):
        """Split text into chunks with overlap"""
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), chunk_size - overlap):
            chunk = ' '.join(words[i:i + chunk_size])
            chunks.append(chunk)
            
        return chunks
    
    def store_document_embeddings(self, file_path):
        """Read a file, chunk it, generate embeddings, and store in database"""
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        chunks = self.chunk_text(content)
        documents_created = 0
        
        for chunk in chunks:
            if chunk.strip():
                embedding = self.generate_embedding(chunk)
                Document.objects.create(
                    content=chunk,
                    embedding=embedding,
                    metadata={'source': os.path.basename(file_path)}
                )
                documents_created += 1
        
        return documents_created
    
    def search_similar_documents(self, query, top_k=3):
        """Search for similar documents using vector similarity"""
        query_embedding = self.generate_embedding(query)
        
        # Use pgvector's cosine distance for similarity search
        similar_docs = Document.objects.annotate(
            distance=CosineDistance('embedding', query_embedding)
        ).order_by('distance')[:top_k]
        
        return [doc.content for doc in similar_docs]


class ChatService:
    """Service for handling chat interactions with OpenAI"""
    
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.embedding_service = EmbeddingService()
    
    def get_response(self, user_message):
        """Get chatbot response using RAG (Retrieval Augmented Generation)"""
        # Search for relevant context
        relevant_contexts = self.embedding_service.search_similar_documents(user_message)
        
        # Build context string
        context = "\n\n".join(relevant_contexts)
        
        # Create system prompt with context
        system_prompt = f"""You are a helpful personal assistant for Orges Avdiu. 
You have access to information about him and should answer questions based on this context.
If you don't know something, say so honestly.

Context about Orges:
{context}

Answer questions naturally and conversationally."""

        # Get response from OpenAI
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7,
            max_tokens=500
        )
        
        bot_response = response.choices[0].message.content
        
        return bot_response, context
