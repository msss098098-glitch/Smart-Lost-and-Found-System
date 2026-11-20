from django.contrib import admin
from .models import Category, Location, ItemReport, Match
admin.site.register(Category); admin.site.register(Location)
@admin.register(ItemReport)
class ItemReportAdmin(admin.ModelAdmin): list_display=('name','report_type','category','location','status','owner','created_at'); list_filter=('report_type','status','category'); search_fields=('name','brand','model','description')
@admin.register(Match)
class MatchAdmin(admin.ModelAdmin): list_display=('lost_item','found_item','overall_score','status','created_at'); list_filter=('status',)
