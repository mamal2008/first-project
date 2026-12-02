from django.urls import path,include
from .views import hello,goodbye,show_student
urlpatterns=[
    path('hello/',hello),
    path('goodbye/',goodbye),
    path('show/',show_student)
]