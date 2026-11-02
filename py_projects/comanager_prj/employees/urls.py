from django.urls import path
from . import views


urlpatterns = [
    # example: /employees/add
    path('add/', views.emp_add, name="emp_add"),

    # example: /employees/3
    path('<int:id>', views.emp_detail, name="emp_detail" ),

    # example: /employees/edit/3
    path('edit/<int:id>', views.emp_edit, name="emp_edit" ),

    # example: /employees/delete/3
    path('delete/<int:id>', views.emp_delete, name="emp_delete" )
]
