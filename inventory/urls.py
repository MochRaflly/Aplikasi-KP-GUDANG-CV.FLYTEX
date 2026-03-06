from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('incoming/', views.incominggoods_list, name='incominggoods_list'),
    path('incoming/add/', views.incominggoods_create, name='incominggoods_create'),
    path('incoming/<int:pk>/edit/', views.incominggoods_edit, name='incominggoods_edit'),
    path('outgoing/', views.outgoinggoods_list, name='outgoinggoods_list'),
    path('outgoing/add/', views.outgoinggoods_create, name='outgoinggoods_create'),
    path('outgoing/<int:pk>/edit/', views.outgoinggoods_edit, name='outgoinggoods_edit'),
]
