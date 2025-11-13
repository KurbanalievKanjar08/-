from apps.settings.views import index  
from django.urls import path

urlpatterns = [
    path('', index, name='index'),
    path('', contact, name='contact'),
]
