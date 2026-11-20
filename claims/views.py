from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from .models import Claim
from items.models import Match
@login_required
def create_claim(request,match_id):
    match=get_object_or_404(Match,pk=match_id)
    if request.method=='POST' and request.POST.get('verification_answer','').strip():
        Claim.objects.get_or_create(match=match,user=request.user,defaults={'verification_answer':request.POST['verification_answer']}); messages.success(request,'Your ownership claim was submitted for admin review.')
    return redirect('item_detail',match.lost_item_id)
@login_required
def review_claim(request,claim_id):
    if not request.user.is_staff: return redirect('dashboard')
    claim=get_object_or_404(Claim,pk=claim_id)
    if request.method=='POST':
        claim.status=request.POST.get('status','REJECTED'); claim.admin_notes=request.POST.get('admin_notes',''); claim.save()
        if claim.status=='APPROVED': claim.match.lost_item.status='RETURNED'; claim.match.found_item.status='RETURNED'; claim.match.lost_item.save(); claim.match.found_item.save()
        messages.success(request,'Claim decision saved.')
    return redirect('admin_dashboard')
