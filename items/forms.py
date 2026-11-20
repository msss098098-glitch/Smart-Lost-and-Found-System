from django import forms
from .models import ItemReport, Category, Location
class ItemReportForm(forms.ModelForm):
    class Meta:
        model=ItemReport
        fields=['report_type','name','category','brand','model','color','description','location','event_date','event_time','image','unique_features','private_description','contact_information']
        widgets={'event_date':forms.DateInput(attrs={'type':'date'}),'event_time':forms.TimeInput(attrs={'type':'time'}),'description':forms.Textarea(attrs={'rows':4}),'unique_features':forms.Textarea(attrs={'rows':3}),'private_description':forms.Textarea(attrs={'rows':3})}
    def clean_image(self):
        image=self.cleaned_data.get('image')
        if image and image.size>2*1024*1024: raise forms.ValidationError('Image must be smaller than 2 MB.')
        if image and image.content_type not in {'image/jpeg','image/png','image/webp'}: raise forms.ValidationError('Only JPG, PNG, or WEBP images are allowed.')
        return image
