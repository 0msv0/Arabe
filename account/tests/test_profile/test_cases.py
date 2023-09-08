from rest_framework import status

test_get_successful_profile = [
    {
        'title': 'successful',
        'data': {
            'phone': '09129998877',
            'password': 'pass'
        },
        'response': {
            '_status_code': status.HTTP_200_OK,
            'user': {'pk': 1,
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
# test_post_unsuccessful_with_wrong_inputs = [
# {
#     'title': 'unsuccessful with wrong pass',
#     'data': {
#         'phone': '09129998877',
#         'password': 'passwo23423rd'
#     },
#     'response': {
#         '_status_code': status.HTTP_401_UNAUTHORIZED,
#         '_message': 'کاربری با این شماره و رمز یافت نشد'
#     }
# },
# {
#     'title': 'unsuccessful with wrong number',
#     'data': {
#         'phone': '09129934877',
#         'password': 'password'
#     },
#     'response': {
#         '_status_code': status.HTTP_401_UNAUTHORIZED,
#         '_message': 'کاربری با این شماره و رمز یافت نشد'
#     }
# }
# ]
