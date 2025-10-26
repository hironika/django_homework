from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('lesson_1/', include('lesson_1.urls')),
    path('lesson_11/', include('lesson_11.urls')),
    path('lesson_1_1/', include('lesson_1_1.urls')),
    path('admin/', admin.site.urls),
]