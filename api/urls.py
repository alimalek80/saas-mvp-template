from django.urls import path
from . import views

app_name = 'api'

urlpatterns = [
    path('', views.ApiHomeView.as_view(), name='home'),
]