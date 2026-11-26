from app.shared.models import TestAttempt


def _start(client, headers, catalogue, subject_index=0, topic_index=0, n=10):
    subject = catalogue["upsc_subjects"][subject_index]
    topics = client.get(f"/api/v1/subjects/{subject.id}/topics", headers=headers)
    assert topics.status_code == 200, topics.text
    topic_id = topics.json()[topic_index]["id"]
    created = client.post(
        "/api/v1/tests/create",
        headers=headers,
        json={"subject_id": str(subject.id), "topic_ids": [topic_id], "num_questions": n},
    )
    assert created.status_code == 200, created.text
    return created.json()


def test_exam_list_includes_access_levels(client, free_user, catalogue):
    r = client.get("/api/v1/exams", headers=free_user["headers"])
    assert r.status_code == 200
    codes = {row["code"]: row for row in r.json()}
    assert "upsc" in codes
    assert codes["upsc"]["access_level"] == "free"
    assert "ssc_cgl" in codes
    assert codes["ssc_cgl"]["is_locked"] is True
    assert "gk" not in codes  # hidden from switcher
    assert codes["upsc"]["category"] == "Civil Services"
    assert codes["upsc"]["short_label"] == "UPSC"
    assert "question_count" in codes["upsc"]


def test_questions_do_not_leak_correct_option(client, paid_upsc_user, catalogue):
    payload = _start(client, paid_upsc_user["headers"], catalogue)
    for q in payload["questions"]:
        assert "correct_option" not in q
        assert "explanation" not in q


def test_empty_submission_scores_zero(client, paid_upsc_user, catalogue):
    payload = _start(client, paid_upsc_user["headers"], catalogue)
    r = client.post(
        f"/api/v1/tests/{payload['test_id']}/submit",
        headers=paid_upsc_user["headers"],
        json={"answers": []},
    )
    assert r.status_code == 200
    body = r.json()
    assert body["correct_count"] == 0
    assert body["score"] == 0
    assert body["incorrect_count"] == len(payload["questions"])


def test_all_correct_and_all_wrong(client, paid_upsc_user, catalogue, db):
    payload = _start(client, paid_upsc_user["headers"], catalogue, n=10)
    from app.shared.models import Question
    from uuid import UUID

    qmap = {str(q.id): q for q in db.query(Question).filter(Question.id.in_([UUID(x["id"]) for x in payload["questions"]]))}
    correct = [{"question_id": q["id"], "selected_option": qmap[q["id"]].correct_option.value} for q in payload["questions"]]
    r = client.post(
        f"/api/v1/tests/{payload['test_id']}/submit",
        headers=paid_upsc_user["headers"],
        json={"answers": correct},
    )
    assert r.status_code == 200
    assert r.json()["correct_count"] == 10
    assert r.json()["accuracy_pct"] == 100

    payload2 = _start(client, paid_upsc_user["headers"], catalogue, topic_index=1, n=10)
    qmap2 = {str(q.id): q for q in db.query(Question).filter(Question.id.in_([UUID(x["id"]) for x in payload2["questions"]]))}
    wrong = []
    for q in payload2["questions"]:
        right = qmap2[q["id"]].correct_option.value
        wrong.append({"question_id": q["id"], "selected_option": "C" if right != "C" else "D"})
    r2 = client.post(
        f"/api/v1/tests/{payload2['test_id']}/submit",
        headers=paid_upsc_user["headers"],
        json={"answers": wrong},
    )
    assert r2.status_code == 200
    assert r2.json()["correct_count"] == 0


def test_invalid_question_ids_ignored(client, paid_upsc_user, catalogue):
    payload = _start(client, paid_upsc_user["headers"], catalogue)
    r = client.post(
        f"/api/v1/tests/{payload['test_id']}/submit",
        headers=paid_upsc_user["headers"],
        json={"answers": [{"question_id": "00000000-0000-0000-0000-000000000000", "selected_option": "A"}]},
    )
    assert r.status_code == 200
    assert r.json()["correct_count"] == 0


def test_malformed_option_treated_as_skip(client, paid_upsc_user, catalogue):
    payload = _start(client, paid_upsc_user["headers"], catalogue)
    qid = payload["questions"][0]["id"]
    r = client.post(
        f"/api/v1/tests/{payload['test_id']}/submit",
        headers=paid_upsc_user["headers"],
        json={"answers": [{"question_id": qid, "selected_option": "Z"}]},
    )
    assert r.status_code == 200
    assert r.json()["correct_count"] == 0


def test_duplicate_submit_rejected_for_practice(client, paid_upsc_user, catalogue, db):
    payload = _start(client, paid_upsc_user["headers"], catalogue)
    body = {"answers": [{"question_id": payload["questions"][0]["id"], "selected_option": "A"}]}
    first = client.post(f"/api/v1/tests/{payload['test_id']}/submit", headers=paid_upsc_user["headers"], json=body)
    assert first.status_code == 200
    second = client.post(f"/api/v1/tests/{payload['test_id']}/submit", headers=paid_upsc_user["headers"], json=body)
    assert second.status_code == 409


def test_progress_and_weak_topics_and_streak(client, paid_upsc_user, catalogue, db):
    payload = _start(client, paid_upsc_user["headers"], catalogue)
    from app.shared.models import Question
    from uuid import UUID

    qmap = {str(q.id): q for q in db.query(Question).filter(Question.id.in_([UUID(x["id"]) for x in payload["questions"]]))}
    # mostly wrong so weak topics populate
    answers = []
    for q in payload["questions"]:
        right = qmap[q["id"]].correct_option.value
        answers.append({"question_id": q["id"], "selected_option": "D" if right != "D" else "C"})
    client.post(f"/api/v1/tests/{payload['test_id']}/submit", headers=paid_upsc_user["headers"], json={"answers": answers})
    progress = client.get("/api/v1/analytics/progress", headers=paid_upsc_user["headers"])
    assert progress.status_code == 200
    weak = client.get("/api/v1/analytics/weak-topics", headers=paid_upsc_user["headers"])
    assert weak.status_code == 200
    me = client.get("/api/v1/me", headers=paid_upsc_user["headers"]).json()
    assert me["streak_count"] >= 1
    hist = client.get("/api/v1/tests/history", headers=paid_upsc_user["headers"])
    assert hist.status_code == 200
    assert len(hist.json()) >= 1


def test_results_persist(client, paid_upsc_user, catalogue):
    payload = _start(client, paid_upsc_user["headers"], catalogue)
    submitted = client.post(
        f"/api/v1/tests/{payload['test_id']}/submit",
        headers=paid_upsc_user["headers"],
        json={"answers": []},
    ).json()
    again = client.get(f"/api/v1/tests/attempts/{submitted['attempt_id']}", headers=paid_upsc_user["headers"])
    assert again.status_code == 200
    assert again.json()["attempt_id"] == submitted["attempt_id"]


def test_gk_full_access_for_free_user(client, free_user, catalogue):
    r = client.get("/api/v1/subjects", params={"exam_code": "gk"}, headers=free_user["headers"])
    assert r.status_code == 200
    assert r.json()[0]["is_locked"] is False
