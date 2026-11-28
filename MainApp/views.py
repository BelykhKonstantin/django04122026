from django.http import HttpResponse
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    print(type(request))
    print(vars(request))
    text = """
        <h1>"Изучаем django"</h1>
        <strong>Автор</strong>: <i>Белых К.В.</i>
    """
    return HttpResponse(text)