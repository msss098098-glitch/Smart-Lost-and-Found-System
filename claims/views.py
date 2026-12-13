from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .models import Claim
from items.models import Match
from notifications.services import notify

@login_required
def create_claim(request,match_id):
    match=get_object_or_404(Match.objects.select_related('lost_item','found_item'),pk=match_id)
    if match.lost_item.owner_id != request.user.id:
        messages.error(request, 'Only the owner of the lost report can submit an ownership claim.')
        return redirect('item_detail', match.lost_item_id)
    if request.method=='POST':
        answer=request.POST.get('verification_answer','').strip
        if not answer:
            messages.error(request,'Please provide the private identifying detail so the reviewer can verify ownership.')
        else:
            claim, created = Claim.objects.update_or_create(match=match,user=request.user,defaults={'verification_answer':answer,'status':'PENDING'})
            match.lost_item.status='CLAIMED'; match.found_item.status='CLAIMED'; match.lost_item.save(); match.found_item.save()
            notify(request.user,'Claim submitted','Your claim was sent to a reviewer. You will be notified when a decision is made.','CLAIM')
            notify(match.found_item.owner,'Claim submitted','A claim was submitted for your found item. A reviewer will verify it before any return.','CLAIM')
            messages.success(request,'Claim submitted for review. The private answer is visible only to the reviewer.')
    return redirect('item_detail',match.lost_item_id)

@login_required
def review_claim(request,claim_id):
    if not request.user.is_staff: return redirect('dashboard')
    claim=get_object_or_404(Claim.objects.select_related('match__lost_item','match__found_item','user'),pk=claim_id)
    if request.method=='POST':
        claim.status=request.POST.get('status','REJECTED'); claim.admin_notes=request.POST.get('admin_notes',''); claim.save()
        if claim.status=='APPROVED':
            claim.match.lost_item.status='RETURNED'; claim.match.found_item.status='RETURNED'; claim.match.lost_item.save(); claim.match.found_item.save()
            notify(claim.user,'Claim approved','Your ownership claim was approved. The item is marked as returned.','RETURNED')
            notify(claim.match.found_item.owner,'Item return confirmed','The reviewer approved the claim and marked the item as returned.','RETURNED')
        else:
            claim.match.lost_item.status='MATCHED'; claim.match.found_item.status='MATCHED'; claim.match.lost_item.save(); claim.match.found_item.save()
            notify(claim.user,'Claim decision','Your claim was not approved. Check the reviewer note on your dashboard.','CLAIM')
        messages.success(request,'Claim decision saved and all involved dashboards were updated.')
    return redirect('admin_dashboard')
