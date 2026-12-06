from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EmployeeForm
from .models import Employee


@login_required
@permission_required('employees.add_employee', raise_exception=True)
def emp_add(req: HttpRequest) -> HttpResponse:
    form = EmployeeForm()

    if req.method == 'POST':
        # bind form data
        form = EmployeeForm(req.POST, req.FILES)
        if form.is_valid():
            form.save()
            messages.success(req, "New Employee User Added Successfully!!")
            return redirect('home')
        else:
            print(form.errors)
    
    return render(req, 'employees/emp_add.html', {'form': form}) 


def emp_detail(req: HttpRequest, id: int)->HttpResponse:
    employee = get_object_or_404(Employee, id=id)
    context = {'employee': employee}
    return render(req, 'employees/emp_detail.html', context)


@login_required
def emp_edit(req: HttpRequest, id: int)->HttpResponse:
    employee = get_object_or_404(Employee, id=id)

    if req.method == 'POST':
        # Handle user's post
        form =  EmployeeForm(req.POST, req.FILES, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            print(form.errors)
    else:
        # populate form on page load (GET)
        form = EmployeeForm(instance=employee)
        
    return render(req, 'employees/emp_edit.html', {'form': form})

@login_required
def emp_delete(req: HttpRequest, id: int)->HttpResponse:
    emp = get_object_or_404(Employee, id=id)
    user_name = emp.full_name()
    emp.delete()
    messages.warning(req, f"user '{user_name}' removed from the employee list")
    return redirect('home')

