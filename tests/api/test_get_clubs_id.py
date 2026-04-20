import pytest
import requests
from jsonschema import validate

from schemas.get_clubs_id_response_schemas import (
    get_clubs_id_response_schema,
    get_clubs_id_unexisting_club_response_schema
)

from tests.api.conftest import test_data


@pytest.mark.order(28)
def test_get_clubs_id_search_exact_club(user_credentials):
    club_id = test_data.club_id
    book_title = test_data.book_title
    book_authors = f'{user_credentials.person_first_name} {user_credentials.person_last_name}'
    publication_year = user_credentials.year

    response = requests.get(f'https://book-club.qa.guru/api/v1/clubs/{club_id}/')
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}\n')

    assert response.status_code == 200
    validate(response_body, schema = get_clubs_id_response_schema)
    assert response_body['id'] == club_id
    assert response_body['bookTitle'] == book_title
    assert response_body['bookAuthors'] == book_authors
    assert response_body['publicationYear'] == publication_year
    assert test_data.book_description in response_body['description']
    assert response_body['telegramChatLink'] == 'https://t.me/qa.guru'
    assert response_body['owner'] == test_data.user_id
    assert response_body['members'][0] == test_data.user_id
    assert response_body['reviews'] == []
    assert response_body['created'] is not None
    assert response_body['modified'] is not None


@pytest.mark.order(29)
def test_get_clubs_id_search_unexisting_club():
    club_id: int = -4

    response = requests.get(f'https://book-club.qa.guru/api/v1/clubs/{club_id}/')
    response_body = response.json()

    print(f'\nStatus code: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}\n')

    assert response.status_code == 404
    validate(response_body, schema = get_clubs_id_unexisting_club_response_schema)
    assert response_body['detail'] == 'No Club matches the given query.'