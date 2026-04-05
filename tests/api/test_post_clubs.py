import pytest
import requests
from jsonschema import validate

from tests.api.conftest import AccessToken

from schemas.post_auth_token_response_schema import (
    success_auth_token_response,
    empty_password_auth_token_response,
    auth_token_without_user_name_response,
    auth_token_with_wrong_password_response,
    auth_token_with_wrong_header_response
)


@pytest.mark.order(12)
def test_add_club_success(user_credentials):
    auth_request_data = {'username': user_credentials[0], 'password': user_credentials[1]}
    auth_request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    auth_response = requests.post(url=auth_request_url, json=auth_request_data)
    response_body = auth_response.json()
    access_token = response_body['access']
    print(f'\nAccess token: {access_token}')

    assert AccessToken.access_token_header in access_token





    # print(f'\nStatus code: {response.status_code}')
    # print(f'Response headers: {response.headers}')
    # print(f'Response body: {response.text}')
    #
    # assert response.status_code == 200
    # validate(response_body, schema=success_auth_token_response)
    #
    # refresh_token = response_body['refresh']
    # # access_token = response_body['access']
    #
    # assert refresh_token != access_token
    # assert refresh_token is not None
    # assert access_token is not None
    # assert len(refresh_token.split('.')) == 3
    # assert len(access_token.split('.')) == 3
    #
    # asses_token_header_payload = '.'.join(access_token.split('.')[:2])
    # print(f'Access token header and payload: {asses_token_header_payload}')


