from django.contrib import admin

from upload_file.models import UploadFile


@admin.register(UploadFile)
class UploadFileAdmin(admin.ModelAdmin):
    list_display = ('filename', 'mimetype', 'owner', 'size',)
    list_filter = ('mimetype',)
