import pytest
import requests
from jsonschema import validate

from schemas.post_users_register_response_schemas import (
    new_user_register_response,
    existing_user_register_response,
    wrong_user_name_register_response,
    empty_password_register_response,
    wrong_header_user_register_response,
    user_register_without_user_name
)

from tests.api.conftest import test_data


@pytest.mark.order(1)
def test_register_user_with_empty_password(user_credentials):
    user_name = user_credentials.user_name
    password = ''

    request_data = {'username': user_name, 'password': password}
    request_url = 'https://book-club.qa.guru/api/v1/users/register/'

    response = requests.post(f'{request_url}', request_data)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 400
    validate(response_body, schema=empty_password_register_response)
    assert response_body['password'][0] == 'This field may not be blank.'


@pytest.mark.order(2)
def test_register_user(user_credentials):
    user_name = user_credentials.user_name
    password = user_credentials.password

    request_data = {'username': user_name, 'password': password}
    request_url = 'https://book-club.qa.guru/api/v1/users/register/'

    response = requests.post(f'{request_url}', request_data)
    response_body = response.json()
    test_data.user_id = response_body['id']
    user_id = test_data.user_id


    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')
    print(f'User id: {user_id}')

    assert response.status_code == 201
    validate(response_body, schema = new_user_register_response)
    assert response_body['username'] == user_name
    assert response_body['firstName'] == ''
    assert response_body['lastName'] == ''
    assert response_body['email'] == ''
    assert response_body['remoteAddr'] is not None


@pytest.mark.order(3)
def test_register_existing_user(user_credentials):
    user_name = user_credentials.user_name
    password = user_credentials.password

    request_data = {'username': user_name, 'password': password}
    request_url = 'https://book-club.qa.guru/api/v1/users/register/'

    response = requests.post(f'{request_url}', request_data)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 400
    validate(response_body, schema = existing_user_register_response)
    assert response_body['username'][0] == 'A user with that username already exists.'


@pytest.mark.order(4)
def test_register_user_with_wrong_user_name(user_credentials):
    user_name = user_credentials.user_name + ' ' + user_credentials.user_name
    password = user_credentials.password

    request_data = {'username': user_name, 'password': password}
    request_url = 'https://book-club.qa.guru/api/v1/users/register/'

    response = requests.post(f'{request_url}', request_data)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 400
    validate(response_body, schema=wrong_user_name_register_response)
    assert response_body['username'][0] == (
        'Enter a valid username. This value may contain only letters, numbers, and @/./+/-/_ characters.'
    )


@pytest.mark.order(5)
def test_register_user_with_wrong_header(user_credentials):
    user_name = user_credentials.user_name
    password = user_credentials.password

    request_header = {'content-type': 'image/png'}
    request_data = {'username': user_name, 'password': password}
    request_url = 'https://book-club.qa.guru/api/v1/users/register/'

    response = requests.post(f'{request_url}', headers=request_header, json=request_data)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 415
    validate(response_body, schema=wrong_header_user_register_response)
    assert response_body['detail'] == 'Unsupported media type \"image/png\" in request.'


@pytest.mark.order(6)
def test_register_user_without_user_name(user_credentials):
    password = user_credentials.password

    request_data = {'password': password}
    request_url = 'https://book-club.qa.guru/api/v1/users/register/'

    response = requests.post(f'{request_url}', request_data)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 400
    validate(response_body, schema=user_register_without_user_name)
    assert response_body['username'][0] == 'This field is required.'