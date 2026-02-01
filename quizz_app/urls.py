
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('account/',include('account.urls')),
    path('quize/',include('quize.urls')),
    path('', include('core.urls')),
    
]

    