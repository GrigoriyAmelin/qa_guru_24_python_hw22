success_auth_token_response = {
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Generated Schema",
  "type": "object",
  "properties": {
    "refresh": {
      "type": "string"
    },
    "access": {
      "type": "string"
    }
  },
  "required": [
    "refresh",
    "access"
  ]
}

empty_password_auth_token_response = {
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Generated Schema",
  "type": "object",
  "properties": {
    "password": {
      "type": "array",
      "items": {
        "type": "string"
      }
    }
  },
  "required": [
    "password"
  ]
}

auth_token_without_user_name_response = {
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Generated Schema",
  "type": "object",
  "properties": {
    "username": {
      "type": "array",
      "items": {
        "type": "string"
      }
    }
  },
  "required": [
    "username"
  ]
}

auth_token_with_wrong_password_response = {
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

auth_token_with_wrong_header_response = auth_token_with_wrong_password_response