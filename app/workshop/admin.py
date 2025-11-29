from django.contrib import admin
from .models import Client, Car, Repair

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'phone', 'contact_person')

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('model', 'client', 'new_price')

@admin.register(Repair)
class RepairAdmin(admin.ModelAdmin):
    list_display = ('start_date', 'car', 'repair_type', 'hours_needed')