import pytest
from faker import Faker


@pytest.fixture(scope='module')
def user_credentials():
    fake_generator = Faker()
    user_name = fake_generator.user_name()
    password = fake_generator.password(length=12, digits=True, upper_case=True, lower_case=True)

    print(f'Generated username: {user_name}')
    print(f'Generated username: {password}')

    yield user_name, password