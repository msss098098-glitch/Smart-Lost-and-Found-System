from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from dashboard.views import home
urlpatterns = [path('admin/', admin.site.urls), path('', home, name='home'), path('accounts/', include('accounts.urls')), path('items/', include('items.urls')), path('claims/', include('claims.urls')), path('dashboard/', include('dashboard.urls')), path('api/', include('items.api_urls'))] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
