from rest_framework.routers import DefaultRouter
from .api import ItemReportViewSet, MatchViewSet
router=DefaultRouter(); router.register('items',ItemReportViewSet,basename='api-items'); router.register('matches',MatchViewSet,basename='api-matches')
urlpatterns=router.urls
