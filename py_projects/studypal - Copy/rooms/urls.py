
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
    path('delete/room/<str:pk>', views.deleteRoom, name="delete-room"),
    path('detail/<str:pk>/', views.roomPage, name="room-page" ),

    path('delete/message/<str:pk>', views.deleteMsg, name="delete-msg"),

    path('user/profile/<str:pk>', views.userProfile, name="user-profile"),
    path('user/profile/edit/', views.userEditProfile, name="edit-profile"),

    path('topics/', views.topicsPage, name='topics'),
    path('activities/', views.activitiesPage, name="activities")
    
]
