"""
URL configuration for goalkart project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Import auth views from store app
from store import views as store_views

urlpatterns = [
    # ================= ADMIN =================
    path('admin/', admin.site.urls),

    # ================= AUTHENTICATION =================
    path('login/', store_views.login_view, name='login'),
    path('logout/', store_views.logout_view, name='logout'),
    path('register/', store_views.register, name='register'),

    # ================= STORE APP =================
    path('', include('store.urls')),  # all shop URLs handled inside store/urls.py
]

# ================= MEDIA FILES (DEVELOPMENT ONLY) =================
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)