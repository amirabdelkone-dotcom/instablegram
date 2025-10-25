from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('form/', views.form, name='form'),
    path('confirm/', views.confirm, name='confirm'),
    path('telecharger-recu/<int:inscription_id>/', views.telecharger_recu, name='telecharger_recu'),
]
