from django.urls import path
from . import views

app_name = 'projects'

urlpatterns = [
    path('', views.ProjectsHomeView.as_view(), name='home'),
]