from rest_framework import status

test_post_successful_login = [
    {
        'title': 'successful',
        'data': {
            'phone': '09129998877',
            'password': 'pass'
        },
        'response': {
            '_status_code': status.HTTP_200_OK
        }
    }
]
test_post_unsuccessful_with_wrong_inputs = [
    {
        'title': 'unsuccessful with wrong pass',
        'data': {
            'phone': '09129998877',
            'password': 'passwo23423rd'
        },
        'response': {
            '_status_code': status.HTTP_401_UNAUTHORIZED,
            '_message': 'کاربری با این شماره و رمز یافت نشد'
        }
    },
    {
        'title': 'unsuccessful with wrong number',
        'data': {
            'phone': '09129934877',
            'password': 'password'
        },
        'response': {
            '_status_code': status.HTTP_401_UNAUTHORIZED,
            '_message': 'کاربری با این شماره و رمز یافت نشد'
        }
    }
]
