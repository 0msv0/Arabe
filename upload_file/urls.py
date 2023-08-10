from django.urls import path

# from accounts.views import login, logout, otp, profile, rbac, register, user_management
from upload_file.views import upload

app_name = 'upload_file'
urlpatterns = [
    path('avatar/', upload.FileUpload.as_view(), name="avatar"),
    path('course-banner/', upload.FileUpload.as_view(), name="course_banner"),
    path('episode/', upload.FileUpload.as_view(), name="episode"),
    path('ticket/', upload.FileUpload.as_view(), name="ticket"),
    path('article/', upload.FileUpload.as_view(), name="article"),
    path('chat/', upload.FileUpload.as_view(), name="chat"),
    path('ready-contract/', upload.FileUpload.as_view(), name="ready_contract"),
    path('question/', upload.FileUpload.as_view(), name="question"),
    path('contract-expertise/', upload.FileUpload.as_view(), name="contract_expertise"),
    path('custom-contract/', upload.FileUpload.as_view(), name="custom_contract"),
    path('banner/', upload.FileUpload.as_view(), name="banner"),
    path('coworker-request/', upload.FileUpload.as_view(), name="coworker_request"),

    path('get-file-url/', upload.GetFile.as_view(), name="get_file_url"),
]
