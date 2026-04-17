from django.http import JsonResponse
from django.shortcuts import render
from .ai import query_ai

def home(request):
    return render(request, 'index.html')

def ask_ai(request):
    query = request.GET.get('q')

    result = query_ai(query)

    return JsonResponse({"response": result})