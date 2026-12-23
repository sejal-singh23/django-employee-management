from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Employee
from .forms import EmployeeForm

def dashboard(request):
    employees = Employee.objects.all()
    return render(request, "dashboard.html", {"employees" : employees})

def add_employee(request):
    if request.method == "POST":

        form = EmployeeForm(request.POST)
        
        if form.is_valid():
            form.save()
            return redirect("employees:dashboard")

        return render(request, "add_employee.html", {"form": form})
    
    new_id = Employee.objects.last().emp_id + 1

    form = EmployeeForm(initial={"emp_id" : new_id})
    
    return render(request, "add_employee.html", {"form": form})

def delete_employee(request, emp_id):
    employee = get_object_or_404(Employee, emp_id = emp_id)

    if request.method == "POST":
        employee.delete()
        return redirect("employees:dashboard")

    return render(request, "delete_confirmation.html", {"employee" : employee})

def update_employee(request, emp_id):

    employee = get_object_or_404(Employee, emp_id = emp_id)

    if request.method == "POST":
        form = EmployeeForm(request.POST, instance=employee)
        
        if form.is_valid():
            form.save()
            return redirect('employees:dashboard')

        return render(request, "add_employee.html", {"form": form})

    else:
        form = EmployeeForm(instance=employee)

    return render(request, "update_employee.html", {"form" : form, "emp_id" : emp_id})
