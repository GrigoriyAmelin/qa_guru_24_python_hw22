import pytest
from faker import Faker

from utils.credential_data import CredentialData
from utils.test_data import TestData


test_data = TestData()


@pytest.fixture(scope='session')
def user_credentials():
    fake_generator = Faker()
    # user_name = fake_generator.user_name()
    # password = fake_generator.password(length=12, digits=True, upper_case=True, lower_case=True)
    # place = fake_generator.city()
    # person_first_name = fake_generator.first_name()
    # person_last_name = fake_generator.last_name()
    # year = int(fake_generator.year())

    credentials = CredentialData(
        user_name=fake_generator.user_name(),
        password=fake_generator.password(length=12, digits=True, upper_case=True, lower_case=True),
        place=fake_generator.city(),
        person_first_name=fake_generator.first_name(),
        person_last_name=fake_generator.last_name(),
        year=int(fake_generator.year())
    )

    print(
        f"""Generated username: {credentials.user_name}
        Generated password: {credentials.password}
        Generated place: {credentials.place}
        Generated first name: {credentials.person_first_name}
        Generated last name: {credentials.person_last_name}
        Generated year: {credentials.year}""")

    yield credentials