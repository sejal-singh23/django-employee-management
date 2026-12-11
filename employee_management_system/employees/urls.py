from django.urls import path 
from . import views

urlpatterns = [
        path("add_emp/", views.add_emp, name="add_emp"),
        path("insert_emp/", views.insert_emp, name="insert_emp"),
        path("", views.show_emps),
]
