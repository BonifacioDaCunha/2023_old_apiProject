# users/urls.py

from django.urls import path
from .views import register, CustomTokenObtainPairView, logout_view, password_change, password_reset, password_reset_confirm, delete_user, list_users

urlpatterns = [
    path('register/', register, name='register'),
    path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('logout/', logout_view, name='logout'),
    path('password_change/', password_change, name='password_change'),
    path('password_reset/', password_reset, name='password_reset'),
    path('password_reset_confirm/', password_reset_confirm, name='password_reset_confirm'),
    path('list_users/', list_users, name='list_users'),
    path('delete_user/<int:user_id>/', delete_user, name='delete_user'),
]
