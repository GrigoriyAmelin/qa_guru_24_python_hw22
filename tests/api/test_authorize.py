import pytest
import requests
from jsonschema import validate

from schemas.post_auth_token_response_schemas import (
    success_auth_token_response,
    empty_password_auth_token_response,
    auth_token_without_user_name_response,
    auth_token_with_wrong_password_response,
    auth_token_with_wrong_header_response
)

from tests.api.conftest import test_data


@pytest.mark.order(7)
def test_auth_token_success(user_credentials):
    user_name = user_credentials.user_name
    password = user_credentials.password

    request_data = {'username': user_name, 'password': password}
    request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    response = requests.post(url=f'{request_url}', json=request_data)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 200
    validate(response_body, schema=success_auth_token_response)

    refresh_token = response_body['refresh']
    access_token = response_body['access']

    assert refresh_token != access_token
    assert refresh_token is not None
    assert access_token is not None
    assert len(refresh_token.split('.')) == 3
    assert len(access_token.split('.')) == 3

    test_data.access_token_header = '.'.join(access_token.split('.')[:1])
    print(f'Access token header and payload: {test_data.access_token_header}')


@pytest.mark.order(8)
def test_auth_token_with_empty_password(user_credentials):
    user_name = user_credentials.user_name
    password = ''

    request_data = {'username': user_name, 'password': password}
    request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    response = requests.post(url=f'{request_url}', json=request_data)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 400
    validate(response_body, schema=empty_password_auth_token_response)
    assert response_body['password'][0] == 'This field may not be blank.'


@pytest.mark.order(9)
def test_auth_token_without_user_name(user_credentials):
    password = user_credentials.password

    request_data = {'password': password}
    request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    response = requests.post(url=f'{request_url}', json=request_data)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 400
    validate(response_body, schema=auth_token_without_user_name_response)
    assert response_body['username'][0] == 'This field is required.'


@pytest.mark.order(10)
def test_auth_token_with_wrong_password(user_credentials):
    user_name = user_credentials.user_name
    password = user_credentials.password + '1'

    request_data = {'username': user_name, 'password': password}
    request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    response = requests.post(url=f'{request_url}', json=request_data)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 401
    validate(response_body, schema=auth_token_with_wrong_password_response)
    assert response_body['detail'] == 'Invalid username or password.'


@pytest.mark.order(11)
def test_auth_token_with_wrong_header(user_credentials):
    user_name = user_credentials.user_name
    password = user_credentials.password

    request_header = {'content-type': 'image/png'}
    request_data = {'username': user_name, 'password': password}
    request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    response = requests.post(f'{request_url}', headers=request_header, json=request_data)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 415
    validate(response_body, schema=auth_token_with_wrong_header_response)
    assert response_body['detail'] == 'Unsupported media type \"image/png\" in request.'