from rest_framework import serializers, viewsets, filters
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import ItemReport, Match
class ItemReportSerializer(serializers.ModelSerializer):
    class Meta: model=ItemReport; fields='__all__'; read_only_fields=['owner','status','created_at','updated_at']
class ItemReportViewSet(viewsets.ModelViewSet):
    queryset=ItemReport.objects.select_related('category','location'); serializer_class=ItemReportSerializer; permission_classes=[IsAuthenticatedOrReadOnly]; filter_backends=[filters.SearchFilter]; search_fields=['name','brand','model','description','color']
    def perform_create(self,serializer): serializer.save(owner=self.request.user)
class MatchSerializer(serializers.ModelSerializer):
    class Meta: model=Match; fields='__all__'
class MatchViewSet(viewsets.ReadOnlyModelViewSet): queryset=Match.objects.all(); serializer_class=MatchSerializer; permission_classes=[IsAuthenticatedOrReadOnly]
