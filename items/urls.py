from django.urls import path
from .views import report_list, create_report, item_detail
urlpatterns=[path('',report_list,name='report_list'),path('new/',create_report,name='create_report'),path('<int:pk>/',item_detail,name='item_detail')]
