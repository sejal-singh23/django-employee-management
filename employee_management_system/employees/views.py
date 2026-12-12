from django.shortcuts import render, redirect

# Create your views here.

def dashboard(request):
    return render(request, "dashboard.html")

def add_employee(request):
    return render(request, "add_employee.html")

def insert_employee(request):
    for i in request.POST:
        print(f"{i} --> {request.POST.get(i)}")
    return redirect("add_employee")
    
