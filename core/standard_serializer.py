from rest_framework import serializers

from common.common import CheckType as ct, CoreFunctions as cf
from core.standard_api import StandardApi


class CustomChoiceField(serializers.ChoiceField):
    def __init__(self, choices, required=True, code=None, **kwargs):
        super().__init__(choices=choices, required=required, **kwargs)
        self.type = 'choice'
        self.code = code


class CustomCharField(serializers.CharField):
    def __init__(self, max_length=None, min_length=None, trim_whitespace=True, required=True, code=None,
                 **kwargs):
        super().__init__(max_length=max_length, min_length=min_length,
                         trim_whitespace=trim_whitespace, required=required, **kwargs)
        self.type = 'str'
        self.code = code


class CustomIntegerField(serializers.IntegerField):
    def __init__(self, min_value=None, max_value=None, required=True, code=None, **kwargs):
        super().__init__(min_value=min_value, max_value=max_value, required=required, **kwargs)
        self.type = 'int'
        self.code = code


class CustomBooleanField(serializers.BooleanField):
    def __init__(self, required=True, code=None, **kwargs):
        super().__init__(required=required, **kwargs)
        self.type = 'bool'
        self.code = code


class CustomJSONField(serializers.JSONField):
    def __init__(self, *, binary=False, required=True, code=None, **kwargs):
        super().__init__(binary=binary, required=required, **kwargs)
        self.type = 'json'
        self.code = code


class CustomListField(serializers.JSONField):
    def __init__(self, *, binary=False, required=True, code=None, type='[str]', **kwargs):
        super().__init__(binary=binary, required=required, **kwargs)
        self.type = type
        self.code = code


class StandardSerializer(serializers.Serializer):
    # VID = CustomIntegerField(required=False, code='00001')

    def validate(self, data):
        data = super().validate(data)

        self.check_fields(data)

        return data

    def to_internal_value(self, data):
        return data

    def check_fields(self, data):
        for key in self.fields.keys():
            field = self.fields[key]
            if field.required and data.get(key) is None:
                raise serializers.ValidationError(
                    {'msg': f'{key} is required', 'code': f'ReqErr{self.fields[key].code}'})
            self.__check_type(self.fields[key].code, data.get(key), self.fields[key].type, key)

    def __check_type(self, code, field_data, field_type, name):
        get_type = {
            'int': ct.is_int,
            'str': ct.is_str,
            'bool': ct.is_bool,
            'list': ct.is_list,
            '[int]': ct.is_int_list,
            '[str]': ct.is_str_list,
            'json': ct.is_json,
        }
        data = field_data
        if field_type not in ['[int]', '[str]', 'list']:
            data = data[0] if isinstance(data, list) else data
        if field_data:
            if field_type == 'choice' and not self.check_choices(name, data):
                raise serializers.ValidationError(detail={'msg': f'{name} has wrong type', 'code': f'TypeErr{code}'})

            if field_type in get_type and not get_type.get(field_type)(data):
                raise serializers.ValidationError(detail={'msg': f'{name} has wrong type', 'code': f'TypeErr{code}'})

    def convert_params(self, standard_api: StandardApi) -> None:
        convert_type = {
            'int': cf.get_int,
            'str': cf.get_str,
            'bool': cf.get_boolean,
            'list': cf.get_list,
            '[int]': cf.get_int_list,
            '[str]': cf.get_list,
            'json': cf.get_json
        }
        temp_params = {}
        for param in standard_api.get_params():
            if self.fields.get(param) is not None:
                field_type = self.fields.get(param).type
                data = standard_api.get_param(param)
                if field_type not in ['[int]', '[str]', 'list']:
                    data = data[0] if isinstance(data, list) else data
                if field_type == 'choice':
                    temp_params[param] = data
                else:
                    temp_params[param] = convert_type.get(field_type)(data)
        standard_api.set_params(temp_params)

    def check_choices(self, name, data):
        if data in self.fields[name].choices:
            return True
        return False


class ListSerializer(StandardSerializer):
    page_index = CustomIntegerField(required=False, code='00002')
    page_size = CustomIntegerField(required=False, code='00003')

    sort_field = CustomIntegerField(required=False, code='00004')
    sort_mode = CustomIntegerField(required=False, code='00005')
