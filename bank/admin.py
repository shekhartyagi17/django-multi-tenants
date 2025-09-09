from django.contrib import admin
from .models import Customer, Account


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name',)


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ('customer', 'account_number', 'balance', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('customer__name', 'account_number')
    raw_id_fields = ('customer',)
