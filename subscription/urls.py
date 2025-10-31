from django.urls import path
from . import views

urlpatterns = [
    path('', views.subscription_form_view, name='subscription_form'),
]
