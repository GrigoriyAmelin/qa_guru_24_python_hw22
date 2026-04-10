update_book_title_club_response = {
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


empty_attributes_response = {
    "$schema": "http://json-schema.org/draft-06/schema#",
    "$ref": "#/definitions/Welcome5",
    "definitions": {
        "Welcome5": {
            "type": "object",
            "additionalProperties": False,
            "properties": {
                "bookTitle": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    }
                },
                "publicationYear": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    }
                },
                "description": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    }
                },
                "telegramChatLink": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    }
                }
            },
            "required": [
                "bookTitle",
                "description",
                "publicationYear",
                "telegramChatLink"
            ],
            "title": "Welcome5"
        }
    }
}

missing_authorization_response = {
    "$schema": "http://json-schema.org/draft-06/schema#",
    "$ref": "#/definitions/Welcome6",
    "definitions": {
        "Welcome6": {
            "type": "object",
            "additionalProperties": False,
            "properties": {
                "detail": {
                    "type": "string"
                }
            },
            "required": [
                "detail"
            ],
            "title": "Welcome6"
        }
    }
}