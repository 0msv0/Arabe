from rest_framework import status

test_post_unsuccessful_article_without_login = [
    {
        'title': 'status',
        'data': {'title': 'test title', 'text': 'test text', 'is_active': True},
        'response': {
            '_status_code': status.HTTP_401_UNAUTHORIZED,
        }
    }
]

test_post_unsuccessful_article_without_not_null_fields = [
    {
        'title': 'status without title',
        'data': {'text': 'test text', 'is_active': True},
        'response': {
            '_status_code': status.HTTP_400_BAD_REQUEST,
        }
    },
    {
        'title': 'status without text',
        'data': {'title': 'test title', 'is_active': True},
        'response': {
            '_status_code': status.HTTP_400_BAD_REQUEST,
        }
    }
]

test_post_unsuccessful_article_without_permission = [
    {
        'title': 'status',
        'data': {'title': 'test title', 'text': 'test text', 'is_active': True},
        'response': {
            '_status_code': status.HTTP_403_FORBIDDEN,
        }
    },
]

test_post_unsuccessful_article_list_without_login = [
    {
        'title': 'status',
        'data': {'title': 'test title', 'text': 'test text', 'is_active': True},
        'response': {
            '_status_code': status.HTTP_401_UNAUTHORIZED,
        }
    }
]