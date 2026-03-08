import json
import sys
import os
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lambda_function import lambda_handler, login


class TestLogin(unittest.TestCase):

    def _make_event(self, username, password):
        return {"body": json.dumps({"username": username, "password": password})}

    # --- login() ---

    def test_login_success(self):
        response = login("admin", "admin123")
        self.assertEqual(response["statusCode"], 200)
        body = json.loads(response["body"])
        self.assertEqual(body["message"], "Login successful")
        self.assertEqual(body["username"], "admin")

    def test_login_wrong_password(self):
        response = login("admin", "wrongpassword")
        self.assertEqual(response["statusCode"], 401)

    def test_login_unknown_user(self):
        response = login("nobody", "password")
        self.assertEqual(response["statusCode"], 401)

    def test_login_missing_username(self):
        response = login("", "password")
        self.assertEqual(response["statusCode"], 400)

    def test_login_missing_password(self):
        response = login("admin", "")
        self.assertEqual(response["statusCode"], 400)

    # --- lambda_handler() ---

    def test_handler_success(self):
        event = self._make_event("user1", "password1")
        response = lambda_handler(event, None)
        self.assertEqual(response["statusCode"], 200)

    def test_handler_invalid_json_body(self):
        event = {"body": "not-json"}
        response = lambda_handler(event, None)
        self.assertEqual(response["statusCode"], 400)

    def test_handler_missing_body(self):
        response = lambda_handler({}, None)
        self.assertEqual(response["statusCode"], 400)

    def test_handler_dict_body(self):
        """Body already parsed as dict (API Gateway can do this)."""
        event = {"body": {"username": "admin", "password": "admin123"}}
        response = lambda_handler(event, None)
        self.assertEqual(response["statusCode"], 200)


if __name__ == "__main__":
    unittest.main()
