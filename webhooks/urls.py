from django.urls import path
from . import views

urlpatterns = [
    path('github/', views.github_listener, name='github_listener'),
    path('dashboard/', views.dashboard, name='dashboard'),
]