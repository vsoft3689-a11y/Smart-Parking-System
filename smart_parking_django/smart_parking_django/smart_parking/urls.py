from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # 🔹 Include all your main app URLs
    path('', include('parking_app.urls')),

    # 🔹 Default Django admin panel
    path('admin/', admin.site.urls),
]

# ✅ Serve static and media files properly during development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
