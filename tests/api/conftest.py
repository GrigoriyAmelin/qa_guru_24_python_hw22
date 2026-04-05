import pytest
from faker import Faker


@pytest.fixture(scope='session')
def user_credentials():
    fake_generator = Faker()
    user_name = fake_generator.user_name()
    password = fake_generator.password(length=12, digits=True, upper_case=True, lower_case=True)

    print(f'\nGenerated username: {user_name}')
    print(f'Generated password: {password}')

    yield user_name, password


class AccessToken:
    access_token_header = None