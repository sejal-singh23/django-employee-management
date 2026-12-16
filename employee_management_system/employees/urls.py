from django.urls import path 
from . import views

app_name = "employees"

urlpatterns = [
        path("add_employee/", views.add_employee, name="add_employee"),
        path("delete_employee/<int:emp_id>", views.delete_employee, name="delete_employee"),
        path("update_employee/<int:emp_id>", views.update_employee, name="update_employee"),
        path("", views.dashboard, name="dashboard"),
]
