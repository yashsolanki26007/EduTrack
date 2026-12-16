from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.role_dashboard, name='role_dashboard'),

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('teacher-dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),

    path('my-attendance/', views.my_attendance, name='my_attendance'),
    path('my-results/', views.my_results, name='my_results'),
    path('my-fees/', views.my_fees, name='my_fees'),
    path('my-notifications/', views.my_notifications, name='my_notifications'),
]
