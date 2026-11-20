from django.contrib.auth.models import User
from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=80, unique=True); description = models.TextField(blank=True)
    def __str__(self): return self.name

class Location(models.Model):
    name = models.CharField(max_length=120, unique=True)
    def __str__(self): return self.name

class ItemReport(models.Model):
    TYPE_CHOICES=[('LOST','Lost'),('FOUND','Found')]
    STATUS_CHOICES=[('PENDING','Pending'),('APPROVED','Approved'),('MATCHED','Possible Match'),('CLAIMED','Claim Requested'),('RETURNED','Returned'),('REJECTED','Rejected'),('CANCELLED','Cancelled'),('EXPIRED','Expired')]
    owner=models.ForeignKey(User,on_delete=models.CASCADE,related_name='item_reports'); report_type=models.CharField(max_length=5,choices=TYPE_CHOICES)
    name=models.CharField(max_length=150); category=models.ForeignKey(Category,on_delete=models.PROTECT,related_name='reports'); brand=models.CharField(max_length=100,blank=True); model=models.CharField(max_length=100,blank=True); color=models.CharField(max_length=60,blank=True)
    description=models.TextField(); location=models.ForeignKey(Location,on_delete=models.PROTECT,related_name='reports'); event_date=models.DateField(); event_time=models.TimeField(null=True,blank=True); image=models.ImageField(upload_to='items/',blank=True,null=True); unique_features=models.TextField(blank=True); private_description=models.TextField(blank=True)
    contact_information=models.CharField(max_length=180); status=models.CharField(max_length=12,choices=STATUS_CHOICES,default='PENDING'); created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
    class Meta: ordering=['-created_at']; indexes=[models.Index(fields=['report_type','status']),models.Index(fields=['event_date']),models.Index(fields=['color'])]
    def __str__(self): return f'{self.get_report_type_display()}: {self.name}'

class Match(models.Model):
    lost_item=models.ForeignKey(ItemReport,on_delete=models.CASCADE,related_name='lost_matches'); found_item=models.ForeignKey(ItemReport,on_delete=models.CASCADE,related_name='found_matches')
    category_score=models.FloatField(default=0); brand_score=models.FloatField(default=0); model_score=models.FloatField(default=0); color_score=models.FloatField(default=0); location_score=models.FloatField(default=0); date_score=models.FloatField(default=0); text_score=models.FloatField(default=0); image_score=models.FloatField(default=0); overall_score=models.FloatField(default=0); status=models.CharField(max_length=20,default='POSSIBLE'); created_at=models.DateTimeField(auto_now_add=True)
    class Meta: unique_together=[('lost_item','found_item')]; ordering=['-overall_score']
