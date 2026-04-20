import pytest
import requests
from jsonschema import validate

from schemas.post_clubs_response_schemas import (
    success_club_creation_response,
    empty_book_title_response,
    missign_book_authors_response,
    missing_authorization_response,
    add_duplicated_club_response
)

from tests.api.conftest import test_data


@pytest.mark.order(12)
def test_add_club_with_empty_book_title(user_credentials):
    auth_request_data = {'username': user_credentials.user_name,'password': user_credentials.password}
    auth_request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    auth_response = requests.post(url=auth_request_url, json=auth_request_data)
    response_body = auth_response.json()
    access_token = response_body['access']
    print(f'\nAccess token: {access_token}')
    assert test_data.access_token_header in access_token

    book_authors = f'{user_credentials.person_first_name} {user_credentials.person_last_name}'
    publication_year = user_credentials.year

    request_header = {'Authorization': f'Bearer {access_token}'}
    request_data = {
        'bookTitle': '',
        'bookAuthors': book_authors,
        'publicationYear': publication_year,
        'description': 'Test description',
        'telegramChatLink': 'https://t.me/qa.guru'
    }
    request_url = 'https://book-club.qa.guru/api/v1/clubs/'

    response = requests.post(url=request_url, headers=request_header, json=request_data)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 400
    validate(response_body, schema=empty_book_title_response)

    assert response_body['bookTitle'][0] == 'This field may not be blank.'


@pytest.mark.order(13)
def test_add_club_with_missing_book_authors(user_credentials):
    auth_request_data = {'username': user_credentials.user_name,'password': user_credentials.password}
    auth_request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    auth_response = requests.post(url=auth_request_url, json=auth_request_data)
    response_body = auth_response.json()
    access_token = response_body['access']
    print(f'\nAccess token: {access_token}')
    assert test_data.access_token_header in access_token

    book_title = f'Lost in {user_credentials.place}'
    publication_year = user_credentials.year

    request_header = {'Authorization': f'Bearer {access_token}'}
    request_data = {
        'bookTitle': book_title,
        'publicationYear': publication_year,
        'description': 'Test description',
        'telegramChatLink': 'https://t.me/qa.guru'
    }
    request_url = 'https://book-club.qa.guru/api/v1/clubs/'

    response = requests.post(url=request_url, headers=request_header, json=request_data)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 400
    validate(response_body, schema=missign_book_authors_response)

    assert response_body['bookAuthors'][0] == 'This field is required.'


@pytest.mark.order(14)
def test_add_club_with_missing_authorization(user_credentials):
    auth_request_data = {'username': user_credentials.user_name,'password': user_credentials.password}
    auth_request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    auth_response = requests.post(url=auth_request_url, json=auth_request_data)
    response_body = auth_response.json()
    access_token = response_body['access']
    print(f'\nAccess token: {access_token}')
    assert test_data.access_token_header in access_token

    book_title = f'Lost in {user_credentials.place}'
    publication_year = user_credentials.year

    request_data = {
        'bookTitle': book_title,
        'publicationYear': publication_year,
        'description': 'Test description',
        'telegramChatLink': 'https://t.me/qa.guru'
    }
    request_url = 'https://book-club.qa.guru/api/v1/clubs/'

    response = requests.post(url=request_url, json=request_data)
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 401
    validate(response_body, schema=missing_authorization_response)

    assert response_body['detail'] == 'Authentication credentials were not provided.'


@pytest.mark.order(15)
def test_add_club_success(user_credentials):
    auth_request_data = {'username': user_credentials.user_name,'password': user_credentials.password}
    auth_request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    auth_response = requests.post(url=auth_request_url, json=auth_request_data)
    response_body = auth_response.json()
    access_token = response_body['access']
    print(f'\nAccess token: {access_token}')
    assert test_data.access_token_header in access_token

    book_title = f'Lost in {user_credentials.place}'
    book_authors = f'{user_credentials.person_first_name} {user_credentials.person_last_name}'
    publication_year = user_credentials.year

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
    test_data.club_id = response_body['id']
    club_id = test_data.club_id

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
    assert response_body['owner'] == test_data.user_id
    assert response_body['members'][0] == test_data.user_id
    assert response_body['reviews'] == []
    assert response_body['created'] is not None
    assert response_body['modified'] is None


@pytest.mark.order(16)
def test_add_duplicated_club(user_credentials):
    auth_request_data = {'username': user_credentials.user_name,'password': user_credentials.password}
    auth_request_url = 'https://book-club.qa.guru/api/v1/auth/token/'

    auth_response = requests.post(url=auth_request_url, json=auth_request_data)
    response_body = auth_response.json()
    access_token = response_body['access']
    print(f'\nAccess token: {access_token}')
    assert test_data.access_token_header in access_token

    book_title = f'Lost in {user_credentials.place}'
    book_authors = f'{user_credentials.person_first_name} {user_credentials.person_last_name}'
    publication_year = user_credentials.year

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

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 400
    validate(response_body, schema=add_duplicated_club_response)

    assert response_body['bookTitle'][0] == 'Book Club with this Book Title already exists.'