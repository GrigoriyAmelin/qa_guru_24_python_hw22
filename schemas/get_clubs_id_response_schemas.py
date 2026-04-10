get_clubs_id_response_schema = {
    "$schema": "http://json-schema.org/draft-06/schema#",
    "$ref": "#/definitions/Welcome4",
    "definitions": {
        "Welcome4": {
            "type": "object",
            "additionalProperties": False,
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
                    "format": "uri",
                    "qt-uri-protocols": [
                        "https"
                    ],
                    "qt-uri-extensions": [
                        ".guru"
                    ]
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
                    "items": {}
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
                "bookAuthors",
                "bookTitle",
                "created",
                "description",
                "id",
                "members",
                "modified",
                "owner",
                "publicationYear",
                "reviews",
                "telegramChatLink"
            ],
            "title": "Welcome4"
        }
    }
}

get_clubs_id_unexisting_club_response_schema = {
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