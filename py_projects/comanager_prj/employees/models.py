from django.db import models

# Create your models here.
class Department(models.Model):
    name = models.CharField(max_length=40)
    location = models.CharField(max_length=40)

    def __str__(self):
        return f"{self.name} - {self.location}"

class Employee(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    image = models.ImageField(upload_to="employees_image", default='user_default.png')
    designation = models.CharField(max_length=50)
    salary = models.IntegerField()
    joining_date = models.DateField()
    is_active = models.BooleanField(default=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, blank=True, null=True)
    manager = models.ForeignKey("self", on_delete=models.SET_NULL, blank=True, null=True )

    def full_name(self):
        return f"{self.first_name} {self.last_name}"
        

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
