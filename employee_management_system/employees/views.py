from django.shortcuts import render, redirect

# Create your views here.

def show_emps(request):
    return render(request, "show_employee.html")

def add_emp(request):
    return render(request, "add_employee.html")

def insert_emp(request):
    for i in request.POST:
        print(f"{i} --> {request.POST.get(i)}")
    return redirect("add_emp")
    
