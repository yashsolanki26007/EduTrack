from django.urls import path
from . import views

urlpatterns = [
    path('', views.exam_list, name='exam_list'),
    path('add/', views.add_exam, name='add_exam'),

    path('results/', views.result_list, name='result_list'),
    path('results/add/', views.add_result, name='add_result'),
    path('results/delete/<int:result_id>/', views.delete_result, name='delete_result'),
]