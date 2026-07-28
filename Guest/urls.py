
from django.urls import path
from Guest import views

app_name = "Guest"

urlpatterns = [
    path('', views.index, name="index"),
    path('Login/', views.Login, name="Login"),
    path('Signup/', views.Signup, name="Signup"),
    path('ajaxplace/',views.ajaxplace,name="ajaxplace"),
]
