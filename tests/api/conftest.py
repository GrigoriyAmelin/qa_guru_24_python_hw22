import pytest
from faker import Faker

from utils.test_data import TestData


@pytest.fixture(scope='session')
def user_credentials():
    fake_generator = Faker()
    user_name = fake_generator.user_name()
    password = fake_generator.password(length=12, digits=True, upper_case=True, lower_case=True)
    place = fake_generator.city()
    person_first_name = fake_generator.first_name()
    person_last_name = fake_generator.last_name()
    year = int(fake_generator.year())


    print(f'\nGenerated username: {user_name}')
    print(f'Generated password: {password}')
    print(f'Generated place: {place}')
    print(f'Generated first name: {person_first_name}')
    print(f'Generated last name: {person_last_name}')
    print(f'Generated year: {year}')


    yield user_name, password, place, person_first_name, person_last_name, year


test_data = TestData()