from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1", include("posts.urls")),
    path("api-auth/", include("rest_framework.urls")),
    path("api/schema", SpectacularAPIView.as_view(), name="api_schema"),
    path(
        "api/schema/swagger",
        SpectacularSwaggerView.as_view(url_name="api_schema"),
        name="api_schema_swagger",
    ),
]
