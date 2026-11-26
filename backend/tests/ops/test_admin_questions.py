"""The admin screen can list a course's questions before withdrawing one."""

ADMIN = {"X-Admin-Key": "test-admin-api-key"}


def test_course_question_list_supports_withdraw(client, catalogue):
    listed = client.get("/api/v1/admin/courses/upsc/questions?limit=5", headers=ADMIN)
    assert listed.status_code == 200, listed.text
    rows = listed.json()
    assert rows
    target = rows[0]
    assert target["subject"]
    assert target["withdrawn"] is False

    withdrawn = client.post(f"/api/v1/admin/questions/{target['id']}/withdraw", headers=ADMIN)
    assert withdrawn.status_code == 200, withdrawn.text

    again = client.get("/api/v1/admin/courses/upsc/questions?limit=100", headers=ADMIN)
    match = next(row for row in again.json() if row["id"] == target["id"])
    assert match["withdrawn"] is True
    assert match["is_active"] is False
