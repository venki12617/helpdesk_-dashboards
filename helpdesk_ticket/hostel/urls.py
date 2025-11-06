from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('warden-dashboard/', views.warden_dashboard, name='warden_dashboard'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
    path('raise-ticket/', views.raise_ticket, name='raise_ticket'),
    path('my-tickets/', views.my_tickets, name='my_tickets'),
    path('feedback/', views.feedback_view, name='feedback'),
    path('student-profile/', views.student_profile, name='student_profile'),
    path('admin-profile/', views.admin_profile, name='admin_profile'),
    path('warden-profile/', views.warden_profile, name='warden_profile'),
    path('logout/', views.logout_view, name='logout'),


]