from django.shortcuts import render


def index(request):
    return render(request,'lesson_1_1/index.html')