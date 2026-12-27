def test_get_activities_returns_available_activities(client):
    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    payload = response.json()
    assert "Chess Club" in payload
    assert payload["Chess Club"]["max_participants"] == 12
    assert isinstance(payload["Chess Club"]["participants"], list)


def test_signup_adds_new_participant(client):
    # Arrange
    email = "newstudent@mergington.edu"

    # Act
    response = client.post(
        "/activities/Science%20Club/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {
        "message": f"Signed up {email} for Science Club",
    }

    participants = client.get("/activities").json()["Science Club"]["participants"]
    assert participants.count(email) == 1


def test_signup_rejects_duplicate_participant(client):
    # Arrange
    email = "michael@mergington.edu"
    original_participants = client.get(
        "/activities"
    ).json()["Chess Club"]["participants"]

    # Act
    response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 400
    assert response.json() == {
        "detail": "Student is already signed up",
    }

    current_participants = client.get(
        "/activities"
    ).json()["Chess Club"]["participants"]
    assert current_participants == original_participants
