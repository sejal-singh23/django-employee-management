from django.urls import path 
from . import views

urlpatterns = [
        path("add_employee/", views.add_employee, name="add_employee"),
        path("insert_employee/", views.insert_employee, name="insert_employee"),
        path("", views.dashboard),
]
