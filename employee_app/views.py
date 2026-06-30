from django.shortcuts import render
from employee_app.models import Employee

def fetchData(request):
    employee=Employee.objects.all()
    return render(request,"employee_app/index.html",{"a":employee})

# Create your views here.
