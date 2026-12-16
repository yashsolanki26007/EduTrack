from django.urls import path
from . import views

urlpatterns = [
    path('', views.notification_list, name='notification_list'),
    path('add/', views.add_notification, name='add_notification'),
    path('read/<int:notification_id>/', views.mark_as_read, name='mark_as_read'),
    path('delete/<int:notification_id>/', views.delete_notification, name='delete_notification'),
]