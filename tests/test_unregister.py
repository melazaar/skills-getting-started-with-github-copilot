import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from src.app import activities, app


class UnregisterTests(unittest.TestCase):
    def setUp(self):
        self.activities = {
            "Chess Club": {
                "participants": ["student+chess@example.com", "other@example.com"]
            }
        }
        self.patch = patch.dict(activities, self.activities, clear=True)
        self.patch.start()
        self.addCleanup(self.patch.stop)
        self.client = TestClient(app)

    def test_unregister_removes_only_the_requested_participant(self):
        response = self.client.delete(
            "/activities/Chess%20Club/signup",
            params={"email": "student+chess@example.com"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(activities["Chess Club"]["participants"], ["other@example.com"])
        self.assertEqual(
            self.client.get("/activities").json()["Chess Club"]["participants"],
            ["other@example.com"],
        )

    def test_unregister_removes_duplicate_entries(self):
        activities["Chess Club"]["participants"].append("student+chess@example.com")

        response = self.client.delete(
            "/activities/Chess%20Club/signup",
            params={"email": "student+chess@example.com"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(activities["Chess Club"]["participants"], ["other@example.com"])

    def test_unknown_activity_and_participant_return_not_found(self):
        unknown_activity = self.client.delete(
            "/activities/Missing/signup", params={"email": "other@example.com"}
        )
        unknown_participant = self.client.delete(
            "/activities/Chess%20Club/signup", params={"email": "missing@example.com"}
        )

        self.assertEqual(unknown_activity.status_code, 404)
        self.assertEqual(unknown_participant.status_code, 404)
        self.assertEqual(
            activities["Chess Club"]["participants"],
            ["student+chess@example.com", "other@example.com"],
        )


if __name__ == "__main__":
    unittest.main()
