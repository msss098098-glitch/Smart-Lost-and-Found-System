from django.contrib.auth.models import User
from django.db import models
from items.models import ItemReport, Match
class Claim(models.Model):
    STATUS_CHOICES=[('PENDING','Pending'),('APPROVED','Approved'),('REJECTED','Rejected')]
    match=models.ForeignKey(Match,on_delete=models.CASCADE,related_name='claims'); user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='claims'); verification_answer=models.TextField(); status=models.CharField(max_length=10,choices=STATUS_CHOICES,default='PENDING'); admin_notes=models.TextField(blank=True); created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
    class Meta: ordering=['-created_at']
