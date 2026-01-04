from django.urls import path
from .views import ChatView, ConversationHistoryView, InitializeDataView

urlpatterns = [
    path('chat/', ChatView.as_view(), name='chat'),
    path('conversations/', ConversationHistoryView.as_view(), name='conversations'),
    path('initialize/', InitializeDataView.as_view(), name='initialize'),
]
