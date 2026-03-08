import json
import hashlib

# Demo user store (username -> sha256-hashed password).
# In production, replace this with a proper database lookup and
# use a strong hashing algorithm (e.g. bcrypt) with per-user salts.
USERS = {
    "admin": hashlib.sha256("admin123".encode()).hexdigest(),
    "user1": hashlib.sha256("password1".encode()).hexdigest(),
}


def _hash_password(password: str) -> str:
    """Return the SHA-256 hex digest of *password*."""
    return hashlib.sha256(password.encode()).hexdigest()


def _build_response(status_code: int, body: dict) -> dict:
    """Return a Lambda proxy-integration-compatible HTTP response."""
    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body),
    }


def login(username: str, password: str) -> dict:
    """
    Validate *username* and *password* against the internal user store.

    Returns a response dict with:
      - 200 on successful authentication.
      - 400 when required fields are missing.
      - 401 when credentials are invalid.
    """
    if not username or not password:
        return _build_response(400, {"message": "username and password are required"})

    hashed = _hash_password(password)
    if USERS.get(username) == hashed:
        return _build_response(200, {"message": "Login successful", "username": username})

    return _build_response(401, {"message": "Invalid credentials"})


def lambda_handler(event: dict, context) -> dict:
    """
    AWS Lambda entry point.

    Expected event body (JSON):
        {
            "username": "<string>",
            "password": "<string>"
        }
    """
    try:
        body = event.get("body", "{}")
        if isinstance(body, str):
            body = json.loads(body)

        username = body.get("username", "")
        password = body.get("password", "")
    except (json.JSONDecodeError, AttributeError):
        return _build_response(400, {"message": "Invalid request body"})

    return login(username, password)
