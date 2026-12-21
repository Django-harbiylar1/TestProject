from datetime import timedelta

from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
from rest_framework.response import Response
from rest_framework.test import APIRequestFactory, APITestCase
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import AccessToken

from .models import Profile


class ProfileSignalTests(APITestCase):
    def test_new_user_gets_one_profile(self) -> None:
        user = User.objects.create_user("alice", password="S3cure-pass-123")
        self.assertEqual(Profile.objects.filter(user=user).count(), 1)

    def test_saving_user_without_profile_does_not_crash(self) -> None:
        """Regression: todo/signals.py used instance.profile.save()."""
        user = User.objects.create_user("bob", password="S3cure-pass-123")
        Profile.objects.filter(user=user).delete()
        user = User.objects.get(pk=user.pk)

        user.first_name = "Bob"
        user.save()

        self.assertEqual(Profile.objects.filter(user=user).count(), 1)

    def test_saving_user_with_profile_keeps_one_profile(self) -> None:
        user = User.objects.create_user("carol", password="S3cure-pass-123")
        user.save()
        self.assertEqual(Profile.objects.filter(user=user).count(), 1)


class _ProtectedView(APIView):
    """Uses the project's default authentication and permission classes."""

    def get(self, request):
        return Response({"username": request.user.username})


class JWTAuthenticationTests(APITestCase):
    def setUp(self) -> None:
        self.user = User.objects.create_user("dave", password="S3cure-pass-123")
        self.factory = APIRequestFactory()
        self.view = _ProtectedView.as_view()

    def _get(self, token: str | None = None):
        headers = {"HTTP_AUTHORIZATION": f"Bearer {token}"} if token else {}
        return self.view(self.factory.get("/protected/", **headers))

    def test_obtain_token_pair(self) -> None:
        response = self.client.post(
            reverse("token_obtain_pair"),
            {"username": "dave", "password": "S3cure-pass-123"},
            format="json",
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)

    def test_obtain_token_wrong_password(self) -> None:
        response = self.client.post(
            reverse("token_obtain_pair"),
            {"username": "dave", "password": "wrong"},
            format="json",
        )
        self.assertEqual(response.status_code, 401)

    def test_refresh_returns_new_access(self) -> None:
        tokens = self.client.post(
            reverse("token_obtain_pair"),
            {"username": "dave", "password": "S3cure-pass-123"},
            format="json",
        ).data
        response = self.client.post(
            reverse("token_refresh"), {"refresh": tokens["refresh"]}, format="json"
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("access", response.data)

    def test_protected_view_rejects_anonymous(self) -> None:
        self.assertEqual(self._get().status_code, 401)

    def test_protected_view_accepts_valid_token(self) -> None:
        response = self._get(str(AccessToken.for_user(self.user)))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["username"], "dave")

    def test_protected_view_rejects_expired_token(self) -> None:
        token = AccessToken.for_user(self.user)
        token.set_exp(from_time=timezone.now() - timedelta(hours=1))
        self.assertEqual(self._get(str(token)).status_code, 401)

    def test_protected_view_rejects_tampered_token(self) -> None:
        token = str(AccessToken.for_user(self.user))
        self.assertEqual(self._get(token[:-2] + "xx").status_code, 401)
