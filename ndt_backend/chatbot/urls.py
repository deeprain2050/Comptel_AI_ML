# chatbot/urls.py
from django.urls import path
from .views import chatbot_response
from . import views

urlpatterns = [
    path('', views.chatbot_home, name='chatbot_home'),
    path('get-response/', chatbot_response, name='chatbot-response'),
]
