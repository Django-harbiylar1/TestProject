import os
from unittest import mock

from django.conf import settings
from django.test import SimpleTestCase

from core.env import env_bool, env_list, env_str


class EnvHelperTests(SimpleTestCase):
    def test_env_bool_true_values(self) -> None:
        for value in ("1", "true", "True", "YES", "on"):
            with mock.patch.dict(os.environ, {"X": value}):
                self.assertTrue(env_bool("X"))

    def test_env_bool_false_and_default(self) -> None:
        with mock.patch.dict(os.environ, {"X": "0"}):
            self.assertFalse(env_bool("X", default=True))
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertFalse(env_bool("X"))
            self.assertTrue(env_bool("X", default=True))

    def test_env_list(self) -> None:
        with mock.patch.dict(os.environ, {"X": " a.com, ,b.com "}):
            self.assertEqual(env_list("X"), ["a.com", "b.com"])
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(env_list("X", default=["localhost"]), ["localhost"])

    def test_env_str(self) -> None:
        with mock.patch.dict(os.environ, {"X": "  "}):
            self.assertEqual(env_str("X", default="d"), "d")


class SecuritySettingsTests(SimpleTestCase):
    def test_no_wildcard_allowed_hosts(self) -> None:
        self.assertNotIn("*", settings.ALLOWED_HOSTS)

    def test_jwt_is_default_authentication(self) -> None:
        drf = settings.REST_FRAMEWORK
        self.assertEqual(
            drf["DEFAULT_AUTHENTICATION_CLASSES"][0],
            "rest_framework_simplejwt.authentication.JWTAuthentication",
        )
        self.assertNotIn(
            "rest_framework.authentication.BasicAuthentication",
            drf["DEFAULT_AUTHENTICATION_CLASSES"],
        )
        self.assertEqual(
            drf["DEFAULT_PERMISSION_CLASSES"],
            ["rest_framework.permissions.IsAuthenticated"],
        )
