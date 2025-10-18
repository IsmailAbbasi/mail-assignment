from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('deliverability.urls')),  # This makes '/' go to deliverability.index
]