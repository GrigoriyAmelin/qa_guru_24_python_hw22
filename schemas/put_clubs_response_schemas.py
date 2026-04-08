update_clubs_success_response = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "title": "Generated Schema",
    "type": "object",
    "properties": {
        "id": {
            "type": "integer"
        },
        "bookTitle": {
            "type": "string"
        },
        "bookAuthors": {
            "type": "string"
        },
        "publicationYear": {
            "type": "integer"
        },
        "description": {
            "type": "string"
        },
        "telegramChatLink": {
            "type": "string",
            "format": "uri"
        },
        "owner": {
            "type": "integer"
        },
        "members": {
            "type": "array",
            "items": {
                "type": "integer"
            }
        },
        "reviews": {
            "type": "array",
            "items": {
                "type": "object"
            }
        },
        "created": {
            "type": "string",
            "format": "date-time"
        },
        "modified": {
            "type": "string",
            "format": "date-time"
        }
    },
    "required": [
        "id",
        "bookTitle",
        "bookAuthors",
        "publicationYear",
        "description",
        "telegramChatLink",
        "owner",
        "members",
        "reviews",
        "created",
        "modified"
    ]
}

update_clubs_with_missing_book_authors_response = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "title": "Generated Schema",
    "type": "object",
    "properties": {
        "bookAuthors": {
            "type": "array",
            "items": {
                "type": "string"
            }
        }
    },
    "required": [
        "bookAuthors"
    ]
}

missing_authorization_response = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "title": "Generated Schema",
    "type": "object",
    "properties": {
        "detail": {
            "type": "string"
        }
    },
    "required": [
        "detail"
    ]
}

wrong_request_method_response = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "title": "Generated Schema",
    "type": "object",
    "properties": {
        "detail": {
            "type": "string"
        }
    },
    "required": [
        "detail"
    ]
}

empty_fields_response = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "title": "Generated Schema",
    "type": "object",
    "properties": {
        "bookTitle": {
            "type": "array",
            "items": {
                "type": "string"
            }
        },
        "bookAuthors": {
            "type": "array",
            "items": {
                "type": "string"
            }
        }
    },
    "required": [
        "bookTitle",
        "bookAuthors"
    ]
}