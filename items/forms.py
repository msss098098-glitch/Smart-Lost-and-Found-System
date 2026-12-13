from django import forms
from .models import ItemReport

MAX_IMAGE_SIZE = 5 * 1024 * 1024
ALLOWED_IMAGE_TYPES = {'image/jpeg', 'image/png', 'image/webp'}
ALLOWED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp'}

class ItemReportForm(forms.ModelForm):
    class Meta:
        model = ItemReport
        fields = ['report_type','name','category','brand','model','color','description','location','event_date','event_time','image','unique_features','private_description','contact_information']
        widgets = {
            'event_date': forms.DateInput(attrs={'type': 'date'}),
            'event_time': forms.TimeInput(attrs={'type': 'time'}),
            'description': forms.Textarea(attrs={'rows': 4}),
            'unique_features': forms.Textarea(attrs={'rows': 3}),
            'private_description': forms.Textarea(attrs={'rows': 3}),
            'image': forms.ClearableFileInput(attrs={'accept': 'image/jpeg,image/png,image/webp'}),
        }
        help_texts = {'private_description': 'Private verification detail. It is never shown on the public report.'}

    def clean_image(self):
        image = self.cleaned_data.get('image')
        if not image:
            return image
        if image.size > MAX_IMAGE_SIZE:
            raise forms.ValidationError('This image is too large. Please choose a JPG, PNG, or WEBP file up to 5 MB.')
        content_type = getattr(image, 'content_type', '')
        extension = '.' + image.name.rsplit('.', 1)[-1].lower() if '.' in image.name else ''
        if content_type not in ALLOWED_IMAGE_TYPES or extension not in ALLOWED_EXTENSIONS:
            raise forms.ValidationError('Unsupported image. Upload a real JPG, PNG, or WEBP file only.')
        try:
            image.image.verify()
            image.seek(0)
        except Exception:
            raise forms.ValidationError('The uploaded file is not a valid readable image.')
        return image
