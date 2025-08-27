from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_doc, name='login'),
    path('logout/', views.logout_doc, name='logout'),
    path('register/', views.register_doc, name='register'),
    path('user/', views.user_doc, name='user'),
    path('password_reset/', views.pass_reset_doc, name='password_reset'),
    path('password_reset_confirm/', views.pass_reset_confirm_doc, name='password_reset_confirm'),
    path('password_change', views.pass_change_doc, name='password_change'),
]
