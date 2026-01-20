from django.urls import path
from .views import (
    home, services, projects, contact,
    store, plant_detail,
    add_to_cart, cart, remove_from_cart,
    checkout, decrease_quantity, increase_quantity
)

urlpatterns = [
    path('', home, name='home'),
    path('services/', services, name='services'),
    path('projects/', projects, name='projects'),
    path('contact/', contact, name='contact'),

    path('store/', store, name='store'),
    path('store/<int:plant_id>/', plant_detail, name='plant_detail'),

    path('cart/', cart, name='cart'),
    path('cart/add/<int:plant_id>/', add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:plant_id>/', remove_from_cart, name='remove_from_cart'),
    path('cart/increase/<int:plant_id>/', increase_quantity, name='increase_quantity'),
path('cart/decrease/<int:plant_id>/', decrease_quantity, name='decrease_quantity'),

    path('checkout/', checkout, name='checkout'),
]











