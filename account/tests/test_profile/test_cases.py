from rest_framework import status

test_get_successful_profile = [
    {
        'title': 'data',
        'data': {
            'phone': '09129998877',
            'password': 'pass'
        },
        'response': {
            '_status_code': status.HTTP_200_OK,
            'user': {'pk': 4,
                     'phone': '09132223344',
                     'first_name': 'sadegh',
                     'last_name': 'alizede',
                     'avatar': 'http://127.0.0.1:8000/static/base/img/default-user-avatar.png',
                     'wallet': 0,
                     'is_admin': False,
                     'location': None,
                     'user_services': None,
                     'sms_count': 0},
            'car': {'tag': 'iran 0',
                    'model': 'bla bla bla bla',
                    'mileage': 10000}
        }
    }
]
test_get_unsuccessful_profile = [
    {
        'title': 'status & message',
        'response': {
            '_status_code': status.HTTP_401_UNAUTHORIZED,
            '_message': 'unauthorized'
        }
    }
]
