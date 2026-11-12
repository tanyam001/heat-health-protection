from django.urls import path
from . import views
from .views import home, ActivityFormView, register
from django.contrib.auth.views import LoginView

urlpatterns = [
    path("", views.home, name="home"),
    path("activity/", views.ActivityFormView.as_view(), name = "activity_form"),
    path("register/", register, name="register"),
    path("accounts/login/", LoginView.as_view(template_name="login.html"), name="login"),
]