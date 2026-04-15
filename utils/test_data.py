class TestData:
    def __init__(self, access_token_header=None, user_id=None, club_id=None, book_title=None, book_description=None):
        self._access_token_header = access_token_header
        self._user_id = user_id
        self._club_id = club_id
        self._book_title = book_title
        self._book_description = book_description

    @property
    def access_token_header(self):
        return self._access_token_header

    @access_token_header.setter
    def access_token_header(self, value):
        self._access_token_header = value

    @property
    def user_id(self):
        return self._user_id

    @user_id.setter
    def user_id(self, value):
        self._user_id = value

    @property
    def club_id(self) -> int:
        return int(self._club_id)

    @club_id.setter
    def club_id(self, value):
        self._club_id = value

    @property
    def book_title(self):
        return self._book_title

    @book_title.setter
    def book_title(self, value):
        self._book_title = value

    @property
    def book_description(self):
        return self._book_description

    @book_description.setter
    def book_description(self, value):
        self._book_description = value

