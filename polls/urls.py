from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('polls/', views.polls_list, name='polls_list'),
    path('polls/<int:poll_id>/', views.poll_detail, name='poll_detail'),
    path('leaders/', views.leaders_list, name='leaders_list'),
    path('leaders/<int:leader_id>/', views.leader_detail, name='leader_detail'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]
