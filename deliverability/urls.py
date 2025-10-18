from django.urls import path
from . import views

app_name = 'deliverability'

urlpatterns = [
    path('', views.index, name='index'),
    path('start-test/', views.start_test, name='start_test'),
    path('check-status/<str:test_code>/', views.check_status, name='check_status'),
    path('process-test/<str:test_code>/', views.process_test, name='process_test'),
    path('report/<str:test_code>/', views.view_report, name='view_report'),
]