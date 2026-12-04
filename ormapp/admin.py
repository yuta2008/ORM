
from django.contrib import admin
from .models import Food

class FoodAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'quantity')

admin.site.register(Food, FoodAdmin)
admin.site.site_header = "Swiggy Food Management"
admin.site.site_title = "Swiggy Admin"
admin.site.index_title = "Welcome to Swiggy"
