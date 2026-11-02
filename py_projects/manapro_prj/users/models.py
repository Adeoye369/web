from django.db import models

# Create your models here.

class User(models.Model):
    user_name = models.CharField(max_length=225)
    user_summary = models.TextField(max_length=2000, blank=True)
    email = models.EmailField()
    num_of_mana = models.SmallIntegerField()
    last_mana_purchased = models.CharField(max_length=225, blank=True)
    time_registered = models.DateField()


class ManaProduct(models.Model):
    prod_name = models.CharField(max_length=225)
    prod_price = models.DecimalField()
    prod_description = models.TextField(max_length=2000, blank=True) 

