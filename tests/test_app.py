def test_root_redirects_to_static_index(client):
    # Arrange
    path = "/"

    # Act
    response = client.get(path)

    # Assert
    assert response.status_code == 307
    assert response.headers["location"] == "/static/index.html"


def test_get_activities_returns_all_activities(client, activities):
    # Arrange
    path = "/activities"

    # Act
    response = client.get(path)

    # Assert
    assert response.status_code == 200
    assert response.json() == activities


def test_signup_adds_participant_to_activity(client, activities):
    # Arrange
    email = "new.student@example.com"

    # Act
    response = client.post(
        "/activities/Drama%20Club/signup", params={"email": email}
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": "Signed up new.student@example.com for Drama Club"}
    assert activities["Drama Club"]["participants"] == [email]


def test_signup_for_unknown_activity_returns_not_found(client):
    # Arrange
    email = "new.student@example.com"

    # Act
    response = client.post("/activities/Missing/signup", params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}


def test_signup_duplicate_participant_returns_bad_request(client):
    # Arrange
    email = "student+chess@example.com"

    # Act
    response = client.post(
        "/activities/Chess%20Club/signup", params={"email": email}
    )

    # Assert
    assert response.status_code == 400
    assert response.json() == {
        "detail": "Student already signed up for this activity"
    }