from django.urls import path
from .views import create_claim, review_claim
urlpatterns=[path('new/<int:match_id>/',create_claim,name='create_claim'),path('<int:claim_id>/review/',review_claim,name='review_claim')]
