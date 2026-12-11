from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path("emps/", include("employees.urls")),
    path("", include("homepage.urls"))
]
