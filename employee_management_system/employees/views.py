from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Employee

def dashboard(request):
    employees = Employee.objects.all()
    return render(request, "dashboard.html", {"employees" : employees})

def add_employee(request):
    if request.method == "POST":
        emp_id = request.POST.get("emp_id")

        if Employee.objects.filter(emp_id = emp_id).exists():
            messages.error(request, "Employee ID already Exists")
            return redirect("add_employee")

        name = request.POST.get("name")
        age = request.POST.get("age")
        department = request.POST.get("department")
        salary = request.POST.get("salary")

        Employee.objects.create(emp_id = emp_id, name = name, age = age,
                                department = department, salary = salary)

        return redirect("dashboard")

    return render(request, "add_employee.html")

def delete_employee(request):
    if request.method == "POST":
        emp_id = request.POST.get("emp_id")

        if not Employee.objects.filter(emp_id = emp_id).exists():
            messages.error(request, "Employee ID does not exists")
            return redirect("delete_employee")

        Employee.objects.filter(emp_id = emp_id).delete()

        return redirect("dashboard")

    return render(request, "delete_employee.html")

def update_employee(request):
    if request.method == "POST":
        emp_id = request.POST.get("emp_id")

        if not Employee.objects.filter(emp_id = emp_id).exists():
            messages.error(request, "Employee ID does not exists")
            return redirect("update_employee")

        employee = Employee.objects.get(emp_id = emp_id)

        return render(request, "employee_details.html", {"employee" : employee})

    return render(request, "update_employee.html")

def new_details(request):
    if not request.method == "POST":
        return redirect("dashboard")

    emp_id = request.POST.get("emp_id")
    name = request.POST.get("name")
    age = request.POST.get("age")
    department = request.POST.get("department")
    salary = request.POST.get("salary")

    employee = Employee.objects.get(emp_id = emp_id)

    employee.name = name
    employee.age = age 
    employee.department = department
    employee.salary = salary 

    employee.save()

    return redirect("dashboard")

