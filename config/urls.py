from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('dashboard.urls')),
    path('students/', include('students.urls')),
    path('teachers/', include('teachers.urls')),
    path('attendance/', include('attendance.urls')),
    path('fees/', include('fees.urls')),
    path('examinations/', include('examinations.urls')),
    path('parents/', include('parents.urls')),
    path('notifications/', include('notifications.urls')),
    path('accounts/', include('accounts.urls')),
 
]