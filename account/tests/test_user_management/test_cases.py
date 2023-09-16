from collections import OrderedDict

from rest_framework import status

test_get_successful_user_list = [
    {
        'title': 'status & data',
        'response': {
            '_status_code': status.HTTP_200_OK,
            '_data': [
                OrderedDict([('pk', 10), ('phone', '09133334455'), ('first_name', 'ali'), ('last_name', 'mohammadi'),
                             ('avatar', 'http://127.0.0.1:8000/static/base/img/default-user-avatar.png')]),
                OrderedDict([('pk', 9), ('phone', '09132223344'), ('first_name', 'sadegh'), ('last_name', 'alizede'),
                             ('avatar', 'http://127.0.0.1:8000/static/base/img/default-user-avatar.png')]),
                OrderedDict([('pk', 8), ('phone', '09131112233'), ('first_name', 'hasan'), ('last_name', 'naghibi'),
                             ('avatar', 'http://127.0.0.1:8000/static/base/img/default-user-avatar.png')])]
        }
    }
]

test_get_successful_user_info = [
    {
        'title': 'status & data',
        'data': {
            'pk': 9
        },
        'response': {
            '_status_code': status.HTTP_200_OK,
            '_data': [OrderedDict(
                [('pk', 9), ('phone', '09132223344'), ('first_name', 'sadegh'), ('last_name', 'alizede'),
                 ('avatar', 'http://127.0.0.1:8000/static/base/img/default-user-avatar.png'), ('wallet', 0),
                 ('is_admin', False), ('location', None), ('user_services', None), ('sms_count', 0)])]
        }
    }
]

test_get_successful_search_user_list = [
    {
        'title': 'status & data',
        'data': {'search_text': 'hasan'},
        'response': {
            '_status_code': status.HTTP_200_OK,
            '_data': [
                OrderedDict([('pk', 8), ('phone', '09131112233'), ('first_name', 'hasan'), ('last_name', 'naghibi'),
                             ('avatar', 'http://127.0.0.1:8000/static/base/img/default-user-avatar.png')])]
        }
    }
]

test_get_unsuccessful_user_list_with_permission_denied = [
    {
        'title': 'status & data',
        'response': {
            '_status_code': status.HTTP_403_FORBIDDEN,
            '_message': 'permission denied'
        }
    }
]

test_get_unsuccessful_user_list_without_login = [
    {
        'title': 'status & data',
        'response': {
            '_status_code': status.HTTP_401_UNAUTHORIZED,
            '_message': 'unauthorized'
        }
    }
]
