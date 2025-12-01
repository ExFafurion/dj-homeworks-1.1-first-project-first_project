from django.http import HttpResponse
from datetime import datetime
import os

def home_view(request):
    return HttpResponse("""
        <h1>Доступные страницы:</h1>
        <ul>
            <li><a href="/current_time/">Текущее время</a></li>
            <li><a href="/workdir/">Содержимое рабочей директории</a></li>
        </ul>
    """)

def time_view(request):
    return HttpResponse(f"Текущее время: {datetime.now()}")

def workdir_view(request):
    files = os.listdir('.')
    return HttpResponse('<br>'.join(files))