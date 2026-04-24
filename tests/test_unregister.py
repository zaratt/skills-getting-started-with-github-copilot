from urllib.parse import quote


def activity_path(activity_name):
    return f"/activities/{quote(activity_name, safe='')}/signup"


def test_unregister_removes_existing_participant(client):
    existing_email = "michael@mergington.edu"

    remove_response = client.delete(
        f"{activity_path('Chess Club')}?email={quote(existing_email, safe='')}"
    )

    assert remove_response.status_code == 200
    assert remove_response.json()["message"] == (
        f"Unregistered {existing_email} from Chess Club"
    )

    activities_response = client.get("/activities")
    participants = activities_response.json()["Chess Club"]["participants"]
    assert existing_email not in participants


def test_unregister_fails_for_unknown_activity(client):
    response = client.delete(
        f"{activity_path('Unknown Club')}?email={quote('student@mergington.edu', safe='')}"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_unregister_fails_when_student_is_not_registered(client):
    response = client.delete(
        f"{activity_path('Chess Club')}?email={quote('not.enrolled@mergington.edu', safe='')}"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Student is not registered in this activity"
