from core.standard_serializer import StandardSerializer, CustomCharField, CustomIntegerField, CustomChoiceField, \
    CustomListField


class GetCostsReportParam(StandardSerializer):
    TYPES = ['repair', 'service','fuel']
    start_date = CustomIntegerField(required=False, code='9000')
    finish_date = CustomIntegerField(required=False, code='9001')
    filter_type = CustomChoiceField(required=False, code='9002', choices=TYPES)
    filter_name = CustomCharField(required=False, code='9003')


class PostExcelReportParam(StandardSerializer):
    start_date = CustomIntegerField(required=False, code='9010')
    finish_date = CustomIntegerField(required=False, code='9011')
    type = CustomListField(required=False, code='9012')


class PostGraphReportParam(StandardSerializer):
    start_date = CustomIntegerField(required=False, code='9020')
