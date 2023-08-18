import re
from django.conf import settings

from car.models import Car


def is_valid_phone(phone: str):
    return re.match(r'^09[0-9]{9}$', phone)


def convert_to_valid_phone(phone: str) -> str:
    if phone.startswith('+98'):
        return phone.replace('+98', '0', 1)
    if phone.startswith('98'):
        return phone.replace('98', '0', 1)
    return phone


def check_password(password):
    if len(password) < int(settings.PASSWORD_LENGTH):
        return False

    password_strength = 0
    if any(i.islower() for i in password):
        password_strength += 25
    if any(i.isupper() for i in password):
        password_strength += 25
    if any(i.isdigit() for i in password):
        password_strength += 25
    if any([x in password for x in ['@', '$', '#', '&', '!']]):
        password_strength += 25

    if password_strength < 70:
        return False
    return True


def edit_profile(user, params):
    if params.get('first_name'):
        user.first_name = params.get('first_name')
    if params.get('last_name'):
        user.last_name = params.get('last_name')
    if params.get('location'):
        user.location = params.get('location')
    if params.get('avatar'):
        user.avatar =params.get('avatar')
    user.save()

    try:
        car = Car.objects.get(user=user)
    except:
        car = Car.objects.create(user=user)

    if params.get('tag'):
        car.tag = params.get('tag')
    if params.get('model'):
        car.model = params.get('model')
    car.save()
