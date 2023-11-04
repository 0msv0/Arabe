from drf_yasg.utils import swagger_auto_schema

from common.common import CoreFunctions
from config.utils import get_config_value
from core.decorators import login_required, is_admin, validate_data
from core.standard_api import StandardApi
from upload_file.models import UploadFile
from upload_file.serializers.upload_file import UploadFileGetParam
from upload_file.utils import (file_uploader, file_validator)


class FileUpload(StandardApi):
    @swagger_auto_schema(auto_schema=None)
    @login_required
    def post(self, request):
        """
        upload one or multiple files(if is allowed), and return their pks,
        send 'file' parameter in Form Data.
        """
        try:
            # get validation constraints, according to request path
            path = self.request.path
            constraints = get_config_value(namespace='upload_file', key=path)
            if not constraints:
                return self.response_400(message='مشکلی پیش آمده است با ادمین تماس بگیرید',
                                         error={'code': 'err16000', 'msg': 'bad path'})
            files = request.FILES.getlist('file')

            if len(files) > constraints.get("count"):
                return self.response_400(message="تعداد فایل ها از تعداد مجاز بیشتر است",
                                         error={'code': 'err16001', 'msg': 'max count'})
            if len(files) == 0:
                return self.response_400(message='ارسال فایل الزامی است', error={'code': 'err16002', 'msg': 'no file'})

            uploaded_files_pks = []
            for file in files:
                status, msg, err = file_validator(file, constraints.get("mime_types"), constraints.get('max_size'))
                if not status:
                    return self.response_400(message=msg, error={'code': err, 'msg': msg})
                upload_file = file_uploader(self.request.user, file, constraints.get("type"), constraints.get("model"))
                # =>get id of uploaded file
                if not upload_file:
                    return self.response_400(message='فایل مورد نظر آپلود نشده است',
                                             error={'code': 'err16004', 'msg': 'err in upload file'})
                uploaded_files_pks.append(upload_file.pk)
            self.log_info(identifier='info16000', msg='upload file')
            return self.response_200_custom(data={'uploaded_files_pks': uploaded_files_pks})
        except Exception as e:
            self.log_error(identifier='err16005', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است')


class GetFile(StandardApi):
    @swagger_auto_schema(
        query_serializer=UploadFileGetParam(),
        tags=["upload file"],
        responses={200: 'درخواست شما با موفقیت انجام شد',
                   404: 'فایل موردنظر یافت نشد'},
    )
    @is_admin
    @validate_data(UploadFileGetParam)
    def get(self, request):
        """
        دریافت لینک فایل

        get file url with pk
        """
        pk = self.get_param('pk')
        try:
            file = UploadFile.objects.get(pk=pk)
            self.log_info(identifier='info16010', msg='get file url')
            return self.response_200_custom(data=CoreFunctions.get_absolute_url(file.file.url))

        except Exception as e:
            self.log_error(identifier='err16010', msg=str(e), stack_info=True)
            return self.response_404(message='فایل موردنظر یافت نشد')
