# EXPERIMENT 02 – SWIGGY FOOD MANAGEMENT SYSTEM

## AIM
To develop a Django application to store and retrieve food details using Object Relational Mapping (ORM).

## DESIGN STEPS

### STEP 1:
Create a Django project.

### STEP 2:
Create a new app named ormapp.

### STEP 3:
Enter the code for models.py and admin.py.

### STEP 4:
Execute Django Admin and create food details.

### STEP 5:
View and manage food details using the Django Admin Panel.

## PROGRAM

### 1. models.py

```python
from django.db import models

class Food(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()

    def __str__(self):
        return self.name
```

### 2. admin.py

```python
from django.contrib import admin
from .models import Food

class FoodAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'quantity')

admin.site.register(Food, FoodAdmin)
admin.site.site_header = "Swiggy Food Management"
admin.site.site_title = "Swiggy Admin"
admin.site.index_title = "Welcome to Swiggy"
```

## OUTPUT

![Swiggy Output](screenshots/output.png)

## RESULT
Thus, the Swiggy Food Management System was successfully created using Django ORM and the Admin Panel.