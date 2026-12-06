
from django.urls import path

from . import views

app_name= 'rooms'

urlpatterns = [

    path('login/', views.loginUser, name="login"),
    path('logout/', views.logoutUser, name="logout"),
    path('register/', views.registerUser, name="register"),

    path('', views.roomHome, name="room-home" ),
    path('add/', views.createRoom, name='create-room'),
    path('edit/<str:pk>/', views.updateRoom, name='update-room'),
    path('delete/<str:pk>', views.deleteRoom, name="delete-room"),
    path('detail/<str:pk>/', views.roomPage, name="room-page" ),
    
]
