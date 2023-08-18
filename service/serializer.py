from core.standard_serializer import StandardSerializer, CustomListField


class PostUserServicesParam(StandardSerializer):
    services = CustomListField(required=True, code='6000', type='[int]')
