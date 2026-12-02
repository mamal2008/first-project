from django.shortcuts import render
from .models import student
def hello(request):
    return render(request,'hello.html')
def goodbye(request):
    return render(request,'goodbye.html')
def show_student(request):
    stu=student.objects.all()
    return render (request,'show_student.html',{'st':stu})