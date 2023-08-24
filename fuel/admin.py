from django.contrib import admin

from fuel.models import Fuel


@admin.register(Fuel)
class FuelAdmin(admin.ModelAdmin):
    list_display = ('uuid', 'user')
