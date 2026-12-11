from typing import override

from django.db import models

class Employee(models.Model):
    emp_id = models.IntegerField()
    name = models.CharField(max_length = 100)
    age = models.IntegerField()
    department = models.CharField(max_length = 100)
    salary = models.IntegerField()

    @override
    def __str__(self):
        return (f"{self.name}, with ID {self.emp_id} is {self.age} years old")
