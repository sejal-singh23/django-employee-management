from django import forms
from .models import Employee

class EmployeeForm(forms.ModelForm):

    age = forms.IntegerField(min_value=18, max_value=60)


    class Meta:
        model = Employee 
        fields = '__all__'

        labels = { "emp_id" : "Employee ID"}

        help_texts = {"emp_id" : "Enter the employee ID"}
