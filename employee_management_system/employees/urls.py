from django.urls import path 
from . import views

urlpatterns = [
        path("add_employee/", views.add_employee, name="add_employee"),
        path("delete_employee/", views.delete_employee, name="delete_employee"),
        path("update_employee/", views.update_employee, name="update_employee"),
        path("new_details/", views.new_details, name="new_details"),
        path("", views.dashboard, name="dashboard"),
]
