from django.http import HttpRequest, HttpResponse
from employees.models import Employee
from django.shortcuts import render


def home(req: HttpRequest)->HttpResponse:
    context = {'employees': Employee.objects.all()}
    return render(req, 'main/home.html', context)