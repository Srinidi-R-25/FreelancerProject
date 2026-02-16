from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('login/', views.choose_login, name='choose_login'),   # choose role
    path('login/recruiter/', views.recruiter_login, name='recruiter_login'),  # actual login form
    path('login/freelancer/', views.freelancer_login, name='freelancer_login'),

    path('freelancer/dashboard/', views.freelancer_dashboard, name='freelancer_dashboard'),
    path('recruiter/dashboard/', views.recruiter_dashboard, name='recruiter_dashboard'),

    path('register/', views.register_view, name='register'),
    path('profile/', views.profile_view, name='profile'),
    path('logout/', views.logout_view, name='logout'),
]



