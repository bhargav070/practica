"""Course lifecycle, question approval, and pinned attempt versions."""

from uuid import UUID

from app.shared.models import AttemptAnswer, Question, TestAttempt

ADMIN = {"X-Admin-Key": "test-admin-api-key"}


def _subject_topic(client, headers, catalogue):
    subject = catalogue["upsc_subjects"][0]
    topics = client.get(f"/api/v1/subjects/{subject.id}/topics", headers=headers)
    assert topics.status_code == 200, topics.text
    return subject, topics.json()[0]["id"]


def test_draft_course_stays_hidden_until_publish(client, free_user):
    created = client.post(
        "/api/v1/admin/courses",
        headers=ADMIN,
        json={"code": "demo_course", "name": "Demo Course", "description": "Added without a deploy"},
    )
    assert created.status_code == 200, created.text
    assert created.json()["lifecycle_state"] == "draft"
    listing = client.get("/api/v1/exams", headers=free_user["headers"])
    assert "demo_course" not in {row["code"] for row in listing.json()}

    published = client.post("/api/v1/admin/courses/demo_course/publish", headers=ADMIN)
    assert published.status_code == 200, published.text
    assert published.json()["is_live"] is True
    listing = client.get("/api/v1/exams", headers=free_user["headers"])
    codes = {row["code"]: row for row in listing.json()}
    assert codes["demo_course"]["lifecycle_state"] == "published"
    assert codes["demo_course"]["sessions_open"] is True
    assert codes["demo_course"]["content_version"] >= 1


def test_disable_blocks_new_session_and_restore_reopens(client, paid_upsc_user, catalogue):
    subject, topic_id = _subject_topic(client, paid_upsc_user["headers"], catalogue)
    started = client.post(
        "/api/v1/tests/create",
        headers=paid_upsc_user["headers"],
        json={"subject_id": str(subject.id), "topic_ids": [topic_id], "num_questions": 5},
    )
    assert started.status_code == 200, started.text

    disabled = client.post("/api/v1/admin/courses/upsc/disable", headers=ADMIN)
    assert disabled.status_code == 200, disabled.text
    assert disabled.json()["lifecycle_state"] == "disabled"

    listing = client.get("/api/v1/exams", headers=paid_upsc_user["headers"])
    upsc = next(row for row in listing.json() if row["code"] == "upsc")
    assert upsc["is_live"] is False
    assert upsc["sessions_open"] is False

    blocked = client.post(
        "/api/v1/tests/create",
        headers=paid_upsc_user["headers"],
        json={"subject_id": str(subject.id), "topic_ids": [topic_id], "num_questions": 5},
    )
    assert blocked.status_code == 409

    submitted = client.post(
        f"/api/v1/tests/{started.json()['test_id']}/submit",
        headers=paid_upsc_user["headers"],
        json={"answers": []},
    )
    assert submitted.status_code == 200, submitted.text

    restored = client.post("/api/v1/admin/courses/upsc/restore", headers=ADMIN)
    assert restored.status_code == 200, restored.text
    again = client.post(
        "/api/v1/tests/create",
        headers=paid_upsc_user["headers"],
        json={"subject_id": str(subject.id), "topic_ids": [topic_id], "num_questions": 5},
    )
    assert again.status_code == 200, again.text


def test_generated_question_is_hidden_until_approved_and_withdraw_is_independent(client, paid_upsc_user, catalogue, db):
    subject, topic_id = _subject_topic(client, paid_upsc_user["headers"], catalogue)
    created = client.post(
        "/api/v1/admin/questions/create",
        headers=ADMIN,
        json={
            "subject_id": str(subject.id),
            "topic_id": topic_id,
            "difficulty": "easy",
            "question_text": "Unverified stem that must not be served",
            "option_a": "A",
            "option_b": "B",
            "option_c": "C",
            "option_d": "D",
            "correct_option": "A",
            "explanation": "Ten is correct because the ratio simplifies to one tenth.",
        },
    )
    assert created.status_code == 200, created.text
    qid = created.json()["id"]
    started = client.post(
        "/api/v1/tests/create",
        headers=paid_upsc_user["headers"],
        json={"subject_id": str(subject.id), "topic_ids": [topic_id], "num_questions": 10},
    )
    assert started.status_code == 200
    assert qid not in {q["id"] for q in started.json()["questions"]}

    approved = client.post(f"/api/v1/admin/questions/{qid}/approve", headers=ADMIN)
    assert approved.status_code == 200, approved.text
    assert approved.json()["verification"]["independent_status"] == "not_run"
    assert approved.json()["verification"]["deterministic_status"] == "pass"
    row = db.query(Question).filter(Question.id == UUID(qid)).one()
    assert row.is_active is True
    assert row.quality_state == "approved"

    withdrawn = client.post(f"/api/v1/admin/questions/{qid}/withdraw", headers=ADMIN)
    assert withdrawn.status_code == 200
    db.refresh(row)
    assert row.withdrawn is True
    assert row.is_active is False
    catalogue_exam = db.query(Question).filter(Question.id == UUID(started.json()["questions"][0]["id"])).one()
    assert catalogue_exam.id != row.id


def test_submit_uses_the_pinned_answer_after_an_edit(client, paid_upsc_user, catalogue, db):
    subject, topic_id = _subject_topic(client, paid_upsc_user["headers"], catalogue)
    started = client.post(
        "/api/v1/tests/create",
        headers=paid_upsc_user["headers"],
        json={"subject_id": str(subject.id), "topic_ids": [topic_id], "num_questions": 1},
    )
    assert started.status_code == 200, started.text
    question = started.json()["questions"][0]
    original = db.query(Question).filter(Question.id == UUID(question["id"])).one()
    original_correct = original.correct_option.value
    revised = client.patch(
        f"/api/v1/admin/questions/{question['id']}",
        headers=ADMIN,
        json={
            "subject_id": str(subject.id),
            "topic_id": topic_id,
            "difficulty": "medium",
            "question_text": original.question_text,
            "option_a": original.option_a,
            "option_b": original.option_b,
            "option_c": original.option_c,
            "option_d": original.option_d,
            "correct_option": "C" if original_correct != "C" else "D",
            "explanation": "revised key",
        },
    )
    assert revised.status_code == 200, revised.text
    submitted = client.post(
        f"/api/v1/tests/{started.json()['test_id']}/submit",
        headers=paid_upsc_user["headers"],
        json={"answers": [{"question_id": question["id"], "selected_option": original_correct}]},
    )
    assert submitted.status_code == 200, submitted.text
    assert submitted.json()["correct_count"] == 1
    assert submitted.json()["detailed"][0]["correct_option"] == original_correct
    attempt = db.query(TestAttempt).filter(TestAttempt.test_id == UUID(started.json()["test_id"])).one()
    answer = db.query(AttemptAnswer).filter(AttemptAnswer.attempt_id == attempt.id).one()
    assert answer.question_version_id is not None


def test_kill_switch_blocks_new_tests(client, paid_upsc_user, catalogue):
    subject, topic_id = _subject_topic(client, paid_upsc_user["headers"], catalogue)
    paused = client.post("/api/v1/admin/kill-switch", headers=ADMIN, json={"enabled": True})
    assert paused.status_code == 200, paused.text
    blocked = client.post(
        "/api/v1/tests/create",
        headers=paid_upsc_user["headers"],
        json={"subject_id": str(subject.id), "topic_ids": [topic_id], "num_questions": 5},
    )
    assert blocked.status_code == 503
    client.post("/api/v1/admin/kill-switch", headers=ADMIN, json={"enabled": False})


def test_course_actions_are_audited(client):
    client.post(
        "/api/v1/admin/courses",
        headers=ADMIN,
        json={"code": "audit_course", "name": "Audit", "description": ""},
    )
    client.post("/api/v1/admin/courses/audit_course/publish", headers=ADMIN)
    rows = client.get("/api/v1/admin/audit", headers=ADMIN)
    assert rows.status_code == 200
    actions = {row["action"] for row in rows.json()}
    assert "course.create" in actions
    assert "course.published" in actions
