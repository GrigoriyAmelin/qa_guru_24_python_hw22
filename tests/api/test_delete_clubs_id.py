import pytest
import requests
from jsonschema import validate

from schemas.delete_clubs_id_response_schemas import (
    delete_unexisting_club_response,
    missing_authorization_response,
    delete_club_duplicated_request_response
)

from tests.api.conftest import test_data


@pytest.mark.order(30)
def test_delete_unexisting_club(user_credentials):
    auth_request_data = {'username': user_credentials.user_name,'password': user_credentials.password}
    auth_request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    auth_response = requests.post(url=auth_request_url, json=auth_request_data)
    response_body = auth_response.json()
    access_token = response_body['access']
    print(f'\nAccess token: {access_token}')
    assert test_data.access_token_header in access_token

    wrong_club_id = test_data.club_id + 1
    request_header = {'Authorization': f'Bearer {access_token}'}
    request_url = f'https://book-club.qa.guru/api/v1/clubs/{wrong_club_id}/'

    response = requests.delete(url=request_url, headers=request_header)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 404
    validate(response_body, schema=delete_unexisting_club_response)

    assert response_body['detail'] == 'No Club matches the given query.'


@pytest.mark.order(31)
def test_delete_club_with_missing_authorization(user_credentials):
    request_url = f'https://book-club.qa.guru/api/v1/clubs/{test_data.club_id}/'

    response = requests.delete(url=request_url)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 401
    validate(response_body, schema=missing_authorization_response)

    assert response_body['detail'] == 'Authentication credentials were not provided.'


@pytest.mark.order(32)
def test_delete_club_success(user_credentials):
    auth_request_data = {'username': user_credentials.user_name,'password': user_credentials.password}
    auth_request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    auth_response = requests.post(url=auth_request_url, json=auth_request_data)
    response_body = auth_response.json()
    access_token = response_body['access']
    print(f'\nAccess token: {access_token}')
    assert test_data.access_token_header in access_token

    request_header = {'Authorization': f'Bearer {access_token}'}
    request_url = f'https://book-club.qa.guru/api/v1/clubs/{test_data.club_id}/'

    response = requests.delete(url=request_url, headers=request_header)
    response_body = response.text

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response_body}')

    assert response.status_code == 204
    assert response_body == ''


@pytest.mark.order(33)
def test_delete_club_duplicated_request(user_credentials):
    auth_request_data = {'username': user_credentials.user_name,'password': user_credentials.password}
    auth_request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    auth_response = requests.post(url=auth_request_url, json=auth_request_data)
    response_body = auth_response.json()
    access_token = response_body['access']
    print(f'\nAccess token: {access_token}')
    assert test_data.access_token_header in access_token

    request_header = {'Authorization': f'Bearer {access_token}'}
    request_url = f'https://book-club.qa.guru/api/v1/clubs/{test_data.club_id}/'

    response = requests.delete(url=request_url, headers=request_header)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 404
    validate(response_body, schema=delete_club_duplicated_request_response)

    assert response_body['detail'] == 'No Club matches the given query.'