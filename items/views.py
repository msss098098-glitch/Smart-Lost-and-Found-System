from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ItemReportForm
from .models import ItemReport, Category, Location
from matching.engine import generate_matches
from notifications.services import notify

def report_list(request):
    qs = ItemReport.objects.select_related('category','location','owner').filter(status__in=['APPROVED','MATCHED','PENDING'])
    q=request.GET.get('q','').strip(); category=request.GET.get('category',''); color=request.GET.get('color',''); location=request.GET.get('location',''); brand=request.GET.get('brand',''); date=request.GET.get('date',''); report_type=request.GET.get('report_type','')
    if q: qs=qs.filter(Q(name__icontains=q)|Q(description__icontains=q)|Q(model__icontains=q)|Q(brand__icontains=q))
    if category: qs=qs.filter(category_id=category)
    if color: qs=qs.filter(color__icontains=color)
    if location: qs=qs.filter(location_id=location)
    if brand: qs=qs.filter(brand__icontains=brand)
    if date: qs=qs.filter(event_date=date)
    if report_type: qs=qs.filter(report_type=report_type)
    return render(request,'items/list.html',{'reports':qs,'categories':Category.objects.all(),'locations':Location.objects.all(),'filters':request.GET})

@login_required
def create_report(request):
    form=ItemReportForm(request.POST or None,request.FILES or None)
    if request.method=='POST' and form.is_valid():
        report=form.save(commit=False); report.owner=request.user; report.status='APPROVED' if request.user.is_staff else 'PENDING'; report.save()
        matches=generate_matches(report)
        notify(request.user,'Report received','Your report was saved. A reviewer will check it and you will be notified about possible matches.','REPORT')
        for match in matches:
            notify(report.owner,'Possible match found',f'A possible match was found for {report.name}. Open your dashboard to review it.','MATCH')
            notify(match.found_item.owner,'Possible match found',f'Your found report may match {report.name}. Please keep the item safe while it is reviewed.','MATCH')
        messages.success(request,'Report submitted. It is now visible in your dashboard and will be reviewed for matching.')
        return redirect('item_detail',report.pk)
    return render(request,'items/form.html',{'form':form})

def item_detail(request,pk):
    report=get_object_or_404(ItemReport.objects.select_related('category','location','owner'),pk=pk)
    matches=report.lost_matches.select_related('found_item')[:5] if report.report_type=='LOST' else report.found_matches.select_related('lost_item')[:5]
    return render(request,'items/detail.html',{'report':report,'matches':matches})
