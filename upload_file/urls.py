from django.urls import path

from upload_file.views import upload

app_name = 'upload_file'
urlpatterns = [
    path('avatar/', upload.FileUpload.as_view(), name="avatar"),
    path('article/', upload.FileUpload.as_view(), name="article"),
    path('get-file-url/', upload.GetFile.as_view(), name="get_file_url"),
]
