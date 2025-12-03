from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('main/', views.main, name='main'),
    path('ai_chatbot/', views.ai_chatbot, name='ai_chatbot'), 
]