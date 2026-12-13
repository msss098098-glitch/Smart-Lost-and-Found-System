from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from items.models import ItemReport, Match
from claims.models import Claim

def home(request):
    stats={'lost':ItemReport.objects.filter(report_type='LOST').count(),'found':ItemReport.objects.filter(report_type='FOUND').count(),'returned':ItemReport.objects.filter(status='RETURNED').count(),'matches':Match.objects.filter(overall_score__gte=70).count()}
    return render(request,'home.html',{'stats':stats,'reports':ItemReport.objects.select_related('category','location')[:6]})
@login_required
def dashboard(request):
    reports=ItemReport.objects.filter(owner=request.user).select_related('category','location'); claims=Claim.objects.filter(user=request.user).select_related('match__lost_item','match__found_item'); notifications=request.user.notifications.all()[:12]
    return render(request,'dashboard.html',{'reports':reports,'claims':claims,'notifications':notifications})
@login_required
def admin_dashboard(request):
    if not request.user.is_staff: return render(request,'403.html',status=403)
    from django.contrib.auth.models import User
    stats={'users':User.objects.count(),'lost':ItemReport.objects.filter(report_type='LOST').count(),'found':ItemReport.objects.filter(report_type='FOUND').count(),'claims':Claim.objects.filter(status='PENDING').count(),'returned':ItemReport.objects.filter(status='RETURNED').count()}
    return render(request,'admin_dashboard.html',{'stats':stats,'claims':Claim.objects.filter(status='PENDING').select_related('match__lost_item','user')[:20]})
