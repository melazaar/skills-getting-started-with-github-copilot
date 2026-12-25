def test_unregister_removes_only_the_requested_participant(client, activities):
    # Arrange
    email = "student+chess@example.com"

    # Act
    response = client.delete(
        "/activities/Chess%20Club/signup", params={"email": email}
    )

    # Assert
    assert response.status_code == 200
    assert activities["Chess Club"]["participants"] == ["other@example.com"]
    assert client.get("/activities").json()["Chess Club"]["participants"] == [
        "other@example.com"
    ]


def test_unregister_removes_duplicate_entries(client, activities):
    # Arrange
    email = "student+chess@example.com"
    activities["Chess Club"]["participants"].append(email)

    # Act
    response = client.delete(
        "/activities/Chess%20Club/signup", params={"email": email}
    )

    # Assert
    assert response.status_code == 200
    assert activities["Chess Club"]["participants"] == ["other@example.com"]


def test_unknown_activity_and_participant_return_not_found(client, activities):
    # Arrange
    email = "other@example.com"

    # Act
    unknown_activity = client.delete(
        "/activities/Missing/signup", params={"email": email}
    )
    unknown_participant = client.delete(
        "/activities/Chess%20Club/signup", params={"email": "missing@example.com"}
    )

    # Assert
    assert unknown_activity.status_code == 404
    assert unknown_participant.status_code == 404
    assert activities["Chess Club"]["participants"] == [
        "student+chess@example.com",
        "other@example.com",
    ]
