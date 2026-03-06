from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('workspaces/', include('workspaces.urls')),
    path('projects/', include('projects.urls')),
    path('billing/', include('billing.urls')),
    path('api/', include('api.urls')),
    path('', include('core.urls')),  # Home page and public routes
]