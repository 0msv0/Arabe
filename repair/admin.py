from django.contrib import admin

from repair.models import Repair


@admin.register(Repair)
class RepairAdmin(admin.ModelAdmin):
    search_fields = ('title',)
    list_display = ('uuid', 'title', 'user')
