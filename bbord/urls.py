from django.urls import path, include
from . import views

app_name = 'bbord'

urlpatterns = [
    path('bbord/create/', views.advert_create, name='advert_create'),
    path('bbord/<int:pk>/', views.advert_detail, name='advert_detail'),

]