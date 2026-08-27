from django.urls import path
from . import views

urlpatterns = [
    path('<str:username>/', views.ChatRoom, name="chat")
]
