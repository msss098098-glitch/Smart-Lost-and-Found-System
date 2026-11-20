from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ItemReportForm
from .models import ItemReport, Category, Location
from matching.engine import generate_matches

def report_list(request):
    qs=ItemReport.objects.select_related('category','location','owner').filter(status__in=['APPROVED','MATCHED','PENDING'])
    q=request.GET.get('q','').strip(); category=request.GET.get('category',''); color=request.GET.get('color',''); location=request.GET.get('location',''); brand=request.GET.get('brand',''); date=request.GET.get('date','')
    if q: qs=qs.filter(Q(name__icontains=q)|Q(description__icontains=q)|Q(model__icontains=q)|Q(brand__icontains=q))
    if category: qs=qs.filter(category_id=category)
    if color: qs=qs.filter(color__icontains=color)
    if location: qs=qs.filter(location_id=location)
    if brand: qs=qs.filter(brand__icontains=brand)
    if date: qs=qs.filter(event_date=date)
    return render(request,'items/list.html',{'reports':qs,'categories':Category.objects.all(),'locations':Location.objects.all(),'filters':request.GET})

@login_required
def create_report(request):
    form=ItemReportForm(request.POST or None,request.FILES or None)
    if request.method=='POST' and form.is_valid():
        report=form.save(commit=False); report.owner=request.user; report.status='APPROVED' if request.user.is_staff else 'PENDING'; report.save(); generate_matches(report)
        messages.success(request,'Report submitted successfully.'); return redirect('item_detail',report.pk)
    return render(request,'items/form.html',{'form':form})

def item_detail(request,pk):
    report=get_object_or_404(ItemReport.objects.select_related('category','location','owner'),pk=pk); matches=report.lost_matches.select_related('found_item')[:5] if report.report_type=='LOST' else report.found_matches.select_related('lost_item')[:5]
    return render(request,'items/detail.html',{'report':report,'matches':matches})
