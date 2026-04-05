from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView
from users.views import login_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', login_view, name='home'),
    path('api/login/', TokenObtainPairView.as_view(), name='login'),
    path('api/', include('records.urls')),
    path('users/', include("users.urls")),
]