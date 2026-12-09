from unittest.mock import patch

from django.db import OperationalError
from django.test import SimpleTestCase


class LivenessTests(SimpleTestCase):
    # база для liveness не нужна
    def test_healthz_returns_ok(self):
        for path in ("/health", "/healthz"):
            with self.subTest(path=path):
                response = self.client.get(path)

                self.assertEqual(response.status_code, 200)
                self.assertEqual(
                    response.json(),
                    {"status": "ok", "service": "hospital-monitoring-api"},
                )

    def test_healthz_allows_only_get(self):
        response = self.client.post("/healthz")

        self.assertEqual(response.status_code, 405)


class ReadinessTests(SimpleTestCase):
    # соединение подменяем, чтобы не поднимать PostgreSQL
    def test_readyz_returns_ok_when_database_answers(self):
        with patch("health.views.connection") as connection:
            connection.cursor.return_value.__enter__.return_value.fetchone.return_value = (1,)

            response = self.client.get("/readyz")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok", "database": "ok"})

    def test_readyz_returns_503_when_database_is_unavailable(self):
        with (
            patch("health.views.connection") as connection,
            self.assertLogs("health.views", level="WARNING"),
        ):
            connection.cursor.side_effect = OperationalError("connection refused")

            response = self.client.get("/readyz")

        self.assertEqual(response.status_code, 503)
        self.assertEqual(
            response.json(),
            {"status": "error", "database": "unavailable"},
        )
