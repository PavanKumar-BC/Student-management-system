from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_login, name='student_login'),
    path('login/', views.student_login, name='student_login'),
     path('contact_admin/', views.contact_admin, name='contact_admin'),
    path('logout/', views.student_logout, name='student_logout'),
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('contact/', views.contact_admin, name='contact_admin'),
    path('download_report/', views.download_report_card, name='download_report_card'),
]
