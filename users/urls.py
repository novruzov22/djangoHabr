from django.urls import path
from django.contrib.auth import views as auth_views

from .views import banned_page

urlpatterns = [
    path("banned/", banned_page, name="banned"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]