from rest_framework import status

test_get_article = [
    {
        'title': 'successful',
        'data': {
            'pk': 1
        },
        'response': {
            '_status_code': status.HTTP_200_OK
        }
    },
    {
        'title': 'unsuccessful with wrong pk',
        'data': {
            'pk': 404
        },
        'response': {
            '_status_code': status.HTTP_404_NOT_FOUND,
            '_message': 'article not found'

        }
    }
]

test_post_article = [
    {
        'title': 'article list successful',
        'response': {
            '_status_code': status.HTTP_200_OK,
            '_array': {'num': 1, 'field': 'title', 'value': 'test'}
        }
    }
]
