from django.contrib import admin

# Register your models here.
from django.contrib import admin
from vai.models import AccountRegistration

@admin.register(AccountRegistration)
class AccountRegistrationAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'mobile', 'created_at')
    search_fields = ('email', 'mobile')
    list_filter = ('created_at',)
