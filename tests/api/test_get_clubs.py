import pytest
import requests
from jsonschema import validate

from schemas.get_clubs_response_schemas import (
    get_clubs_response_schema,
    get_clubs_page_length_response_schema,
    get_clubs_unexisting_page_response_schema
)

from tests.api.conftest import test_data


@pytest.mark.order(17)
def test_get_clubs_search_exact_club(user_credentials):
    page: int = 1
    page_size: int = 10
    book_title: str = f'Lost in {user_credentials.place}'
    book_authors = f'{user_credentials.person_first_name} {user_credentials.person_last_name}'
    publication_year = user_credentials.year

    params = {'page': page, 'page_size': page_size, 'search': book_title}
    request_url = 'https://book-club.qa.guru/api/v1/clubs/'

    response = requests.get(f'{request_url}', params=params)
    response_body = response.json()
    response_body_results_object = response_body['results'][0]

    print(f'\nStatus code test 17: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}\n')

    assert response.status_code == 200
    validate(response_body, schema = get_clubs_response_schema)
    assert response_body['count'] == 1
    assert response_body['next'] is None
    assert response_body['previous'] is None

    assert response_body_results_object['bookTitle'] == book_title
    assert response_body_results_object['bookAuthors'] == book_authors
    assert response_body_results_object['publicationYear'] == publication_year
    assert 'Test description' in response_body_results_object['description']
    assert response_body_results_object['telegramChatLink'] == 'https://t.me/qa.guru'
    assert response_body_results_object['owner'] == test_data.user_id
    assert response_body_results_object['members'][0] == test_data.user_id
    assert response_body_results_object['reviews'] == []
    assert response_body_results_object['created'] is not None
    assert response_body_results_object['modified'] is None


@pytest.mark.order(18)
def test_get_clubs_page_length():
    page: int = 1
    page_size: int = 9

    params = {'page': page, 'page_size': page_size}
    request_url = 'https://book-club.qa.guru/api/v1/clubs/'

    response = requests.get(f'{request_url}', params=params)
    response_body = response.json()
    results_count = len(response_body['results'])
    response_body_results_object_zero = response_body['results'][0]
    response_body_results_object_eight = response_body['results'][8]

    print(f'\nStatus code test 18: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')
    print(f'Number of results: {results_count}\n')

    assert response.status_code == 200
    validate(response_body, schema = get_clubs_page_length_response_schema)
    assert response_body['count'] is not None
    assert response_body['next'] == "https://book-club.qa.guru/api/v1/clubs/?page=2&page_size=9"
    assert response_body['previous'] is None
    assert response_body_results_object_zero['id'] == 1
    assert response_body_results_object_eight['id'] == 9
    assert results_count == page_size


@pytest.mark.order(19)
def test_get_clubs_unexisting_page():
    page: int = 185
    page_size: int = 100

    params = {'page': page, 'page_size': page_size}
    request_url = 'https://book-club.qa.guru/api/v1/clubs/'

    response = requests.get(f'{request_url}', params=params)
    response_body = response.json()

    print(f'\nStatus code test 19: {response.status_code}')
    print(f'Response headers: {response.headers}')
    print(f'Response body: {response.text}')

    assert response.status_code == 404
    validate(response_body, schema = get_clubs_unexisting_page_response_schema)
    assert response_body['detail'] == 'Invalid page.'
    assert 'next' not in response_body
    assert 'previous' not in response_body