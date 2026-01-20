from django.urls import path
from .views import store, plant_detail

urlpatterns = [
    path('', store, name='store'),
    path('<int:plant_id>/', plant_detail, name='plant_detail'),
]
