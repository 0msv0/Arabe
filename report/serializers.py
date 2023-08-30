from core.standard_serializer import StandardSerializer, CustomCharField, CustomIntegerField, CustomChoiceField


class GetCostsReportParam(StandardSerializer):
    TYPES = ['repair', 'service']
    start_date = CustomIntegerField(required=False, code='9000')
    finish_date = CustomIntegerField(required=False, code='9001')
    filter_type = CustomChoiceField(required=False, code='9002', choices=TYPES)
    filter_name = CustomCharField(required=False, code='9003')
