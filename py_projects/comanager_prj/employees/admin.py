from django.contrib import admin

from .models import Department, Employee


class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'salary','designation', 'department','manager', 'is_active']  # noqa: RUF012
    list_editable = ['salary', 'designation','is_active']  # noqa: RUF012

admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Department)
