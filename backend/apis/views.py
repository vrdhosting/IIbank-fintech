from django.http import JsonResponse
from django.shortcuts import render

# Create your views here.
def endpoint_view(request):
    # Logic for handling the API endpoint
    data = {
        'status': 'success',
        'message': 'Hello, this is the API endpoint response!'
    }  
    return JsonResponse(data)
