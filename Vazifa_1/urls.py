
from django.contrib import admin
from django.urls import path
from vazifa_1_app.views import v1app




urlpatterns = [
    path('admin/', admin.site.urls),
    path('', v1app)
]
