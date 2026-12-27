from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    # Built-in Django administration
    path("admin/", admin.site.urls),

    # Public Website
    path("", include("apps.content.urls")),

    # User Panel
    path("accounts/", include("apps.learners.urls")),
    path("orders/", include("apps.orders.urls")),

    # Web Admin
    path("dashboard/", include("apps.admin_web.urls")),
    path("payments/", include("apps.payments.urls")),
    path("contact/", include("apps.enquiries.urls")),
]


# Serve uploaded media during local development only
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )