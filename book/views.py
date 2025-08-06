from django.shortcuts import render
from .models import *

def main(request):
    books = Book.objects.all()
    return render(request=request, template_name='main.html', context={'context': books})
