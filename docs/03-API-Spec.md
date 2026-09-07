# API Specification - UPSC Practice AI (Phase 1)

Base URL (example): `/api/v1`

Auth mode: JWT Bearer token.

## 1. Auth APIs

### POST `/auth/signup`

Request:

```json
{
  "email": "aspirant@example.com",
  "password": "StrongPass123!",
  "full_name": "Aman Sharma"
}
```

Response:

```json
{
  "user_id": "9d7f...",
  "token": "jwt_token",
  "expires_in": 3600
}
```

### POST `/auth/login`

Request:

```json
{
  "email": "aspirant@example.com",
  "password": "StrongPass123!"
}
```

Response:

```json
{
  "token": "jwt_token",
  "refresh_token": "refresh_token"
}
```

## 2. Content APIs

### GET `/subjects?exam=upsc_cse_prelims`

Response:

```json
[
  {"id":"sub_polity","name":"Polity"},
  {"id":"sub_history","name":"History"},
  {"id":"sub_geography","name":"Geography"}
]
```

### GET `/topics/{subjectId}`

Response:

```json
[
  {"id":"top_fr","name":"Fundamental Rights"},
  {"id":"top_parliament","name":"Parliament"}
]
```

## 3. Test Engine APIs

### POST `/tests/create`

Request:

```json
{
  "exam_id": "upsc_cse_prelims",
  "subject_id": "sub_polity",
  "topic_id": "top_fr",
  "question_count": 30
}
```

Response:

```json
{
  "test_id": "test_123",
  "time_limit_sec": 3600,
  "questions": [
    {
      "id": "q1",
      "stem": "Which of the following statements is correct?",
      "options": {
        "A": "Option A",
        "B": "Option B",
        "C": "Option C",
        "D": "Option D"
      }
    }
  ]
}
```

### POST `/tests/submit`

Request:

```json
{
  "test_id": "test_123",
  "answers": [
    {"question_id":"q1","selected_option":"B","time_spent_sec":52},
    {"question_id":"q2","selected_option":"D","time_spent_sec":40}
  ]
}
```

Response:

```json
{
  "attempt_id": "att_987",
  "score": 22,
  "correct_count": 22,
  "incorrect_count": 8,
  "accuracy_pct": 73.33,
  "weak_topics": [
    {"topic_id":"top_fr","accuracy_pct":55.0}
  ],
  "detailed": [
    {
      "question_id":"q1",
      "is_correct": true,
      "correct_option":"B",
      "explanation":"Detailed explanation here."
    }
  ]
}
```

## 4. User and Analytics APIs

### GET `/analytics/me`

Response:

```json
{
  "overall_accuracy_pct": 68.4,
  "tests_attempted": 41,
  "weak_topics": [
    {"topic_id":"top_parliament","accuracy_pct":49.5}
  ],
  "streak_days": 7
}
```

### GET `/profile`

Response:

```json
{
  "user_id":"9d7f...",
  "full_name":"Aman Sharma",
  "email":"aspirant@example.com",
  "plan":"starter",
  "streak_count":7
}
```

## 5. Subscription API

### POST `/subscribe`

Request:

```json
{
  "plan": "premium",
  "provider": "razorpay"
}
```

Response:

```json
{
  "subscription_id":"sub_456",
  "checkout_url":"https://checkout.razorpay.com/..."
}
```

## 6. Admin API

### POST `/admin/generate-questions`

Request:

```json
{
  "exam_id":"upsc_cse_prelims",
  "subject_id":"sub_polity",
  "topic_id":"top_fr",
  "count":200,
  "prompt_version":"v1.3"
}
```

Response:

```json
{
  "job_id":"job_abc",
  "status":"queued"
}
```

## 7. Error Format (Standard)

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "question_count must be one of 10, 30, 50",
    "details": {}
  }
}
```

## 8. API Design Notes

- All create/submit endpoints are idempotency-key compatible.
- Test submissions should be atomic transactions.
- Version endpoints early (`/api/v1`) to avoid breaking clients.
- Add rate limits for auth and admin generation endpoints.

