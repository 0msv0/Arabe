from django.contrib import admin

from car.models import Car


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    search_fields = ('user',)
    list_display = ('user', 'model', 'tag')
