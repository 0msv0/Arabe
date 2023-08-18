from django.contrib import admin

from account.models import User
from django.contrib.auth.models import User as django_default_user

# admin.site.unregister(django_default_user)

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    search_fields = ('phone',)
    list_display = ('pk', 'phone',  'first_name', 'last_name', 'is_admin', 'is_active')
    list_filter = ('is_active', 'is_admin')
