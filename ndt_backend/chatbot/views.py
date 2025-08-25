# chatbot/views.py
from django.http import JsonResponse
from .chatbot_core import get_bot_response
from django.shortcuts import render

def chatbot_home(request):
    return render(request, 'chatbot.html')

def chatbot_response(request):
    if request.method == 'GET':
        user_message = request.GET.get('message')
        response = get_bot_response(user_message)
        return JsonResponse({'response': response})
