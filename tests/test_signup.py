from urllib.parse import quote


def activity_path(activity_name):
    return f"/activities/{quote(activity_name, safe='')}/signup"


def test_signup_adds_new_participant(client):
    new_email = "new.student@mergington.edu"

    signup_response = client.post(
        f"{activity_path('Chess Club')}?email={quote(new_email, safe='')}"
    )

    assert signup_response.status_code == 200
    assert signup_response.json()["message"] == (
        f"Signed up {new_email} for Chess Club"
    )

    activities_response = client.get("/activities")
    participants = activities_response.json()["Chess Club"]["participants"]
    assert new_email in participants


def test_signup_fails_for_unknown_activity(client):
    response = client.post(
        f"{activity_path('Unknown Club')}?email={quote('student@mergington.edu', safe='')}"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_signup_fails_when_student_is_already_registered(client):
    response = client.post(
        f"{activity_path('Chess Club')}?email={quote('michael@mergington.edu', safe='')}"
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up"
