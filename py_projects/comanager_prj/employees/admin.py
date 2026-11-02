from django.contrib import admin
from .models import Employee, Department

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'salary','designation', 'department','manager', 'is_active']
    list_editable = ['salary', 'designation','is_active']

admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Department)
