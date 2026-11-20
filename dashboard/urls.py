from django.urls import path
from .views import dashboard, admin_dashboard
urlpatterns=[path('',dashboard,name='dashboard'),path('admin/',admin_dashboard,name='admin_dashboard')]
