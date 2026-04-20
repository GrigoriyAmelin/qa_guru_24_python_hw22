from dataclasses import dataclass

@dataclass
class CredentialData:
    user_name: str
    password: str
    place: str
    person_first_name: str
    person_last_name: str
    year: int