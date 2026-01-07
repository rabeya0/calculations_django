from django.shortcuts import render, redirect, get_object_or_404
from decimal import Decimal
from .models import EmployeeSalary


def Employee(request):
    employees = EmployeeSalary.objects.all()
    return render(request, 'Employee.html', {'employee': employees})


def Add_Employee(request):
    if request.method == 'POST':
        EmployeeSalary.objects.create(
            name=request.POST.get('name'),
            basic_salary=Decimal(request.POST.get('basic_salary') or '0'),
            overtime_hours=int(request.POST.get('overtime_hours') or 0),
            hra_percent=Decimal(request.POST.get('hra_percent') or '0'),
            da_percent=Decimal(request.POST.get('da_percent') or '0'),
            ta_percent=Decimal(request.POST.get('ta_percent') or '0'),
            bonus=Decimal(request.POST.get('bonus') or '0'),
        )
        return redirect('Employee')
    return render(request, 'Add_Employee.html')



def Edit_Employee(request, id):
    employee = get_object_or_404(EmployeeSalary, id=id)
    if request.method == 'POST':
        employee.name = request.POST.get('name')
        employee.basic_salary = Decimal(request.POST.get('basic_salary') or '0')
        employee.overtime_hours = int(request.POST.get('overtime_hours') or 0)
        employee.hra_percent = Decimal(request.POST.get('hra_percent') or '0')
        employee.da_percent = Decimal(request.POST.get('da_percent') or '0')
        employee.ta_percent = Decimal(request.POST.get('ta_percent') or '0')
        employee.bonus = Decimal(request.POST.get('bonus') or '0')
        employee.save()  # <-- calculations happen automatically here
        return redirect('Employee')
    return render(request, 'Edit_Employee.html', {'employee': employee})



def delete_Employee(request, id):
    get_object_or_404(EmployeeSalary, id=id).delete()
    return redirect('Employee')
