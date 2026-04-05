import pytest
import requests
from jsonschema import validate

from tests.api.conftest import SharedData

from schemas.post_clubs_response_schemas import (
    success_club_creation_response
    # empty_password_auth_token_response,
    # auth_token_without_user_name_response,
    # auth_token_with_wrong_password_response,
    # auth_token_with_wrong_header_response
)


@pytest.mark.order(12)
def test_add_club_success(user_credentials):
    auth_request_data = {'username': user_credentials[0],'password': user_credentials[1]}
    auth_request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    auth_response = requests.post(url=auth_request_url, json=auth_request_data)
    response_body = auth_response.json()
    access_token = response_body['access']
    print(f'\nAccess token: {access_token}')
    assert SharedData.access_token_header in access_token

    book_title = f'Lost in {user_credentials[2]}'
    book_authors = f'{user_credentials[3]} {user_credentials[4]}'
    publication_year = user_credentials[5]

    request_header = {'Authorization': f'Bearer {access_token}'}
    request_data = {
        'bookTitle': book_title,
        'bookAuthors': book_authors,
        'publicationYear': publication_year,
        'description': 'Test description',
        'telegramChatLink': 'https://t.me/qa.guru'
    }
    request_url = 'https://book-club.qa.guru/api/v1/clubs/'

    response = requests.post(url=request_url, headers=request_header, json=request_data)
    response_body = response.json()
    SharedData.club_id = response_body['id']
    club_id = SharedData.club_id

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')
    print(f'Club id: {club_id}')

    assert response.status_code == 201
    validate(response_body, schema=success_club_creation_response)

    assert response_body['bookTitle'] == book_title
    assert response_body['bookAuthors'] == book_authors
    assert response_body['publicationYear'] == publication_year
    assert response_body['description'] == 'Test description'
    assert response_body['telegramChatLink'] == 'https://t.me/qa.guru'
    assert response_body['owner'] == SharedData.user_id
    assert response_body['members'][0] == SharedData.user_id
    assert response_body['reviews'] == []
    assert response_body['created'] is not None
    assert response_body['modified'] is None