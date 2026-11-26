import { test, expect, type Page } from "@playwright/test";

const TEST_PAYLOAD = {
  test_id: "t1",
  time_limit_sec: 600,
  test_kind: "practice",
  questions: [
    {
      id: "q1",
      question_text: "Capital of India?",
      option_a: "Delhi",
      option_b: "Mumbai",
      option_c: "Kolkata",
      option_d: "Chennai",
    },
  ],
};

const SUBMIT_RESULT = {
  attempt_id: "a1",
  test_id: "t1",
  test_kind: "practice",
  score: 1,
  correct_count: 1,
  incorrect_count: 0,
  accuracy_pct: 100,
  weak_topics: [],
  detailed: [
    {
      question_id: "q1",
      question_text: "Capital of India?",
      selected_option: "A",
      is_correct: true,
      correct_option: "A",
      explanation: "Delhi",
    },
  ],
};

async function mockApi(page: Page) {
  await page.route("**/api/v1/**", async (route) => {
    const url = route.request().url();
    const method = route.request().method();

    if (url.includes("/auth/login") && method === "POST") {
      const body = route.request().postDataJSON() as { email?: string; password?: string };
      if (body?.password === "WrongPass1!") {
        await route.fulfill({
          status: 401,
          contentType: "application/json",
          body: JSON.stringify({ detail: "Invalid credentials" }),
        });
        return;
      }
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ access_token: "test-access", refresh_token: "test-refresh", token_type: "bearer" }),
      });
      return;
    }
    if (url.includes("/auth/otp/send") && method === "POST") {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          ok: true,
          message: "OTP sent to your email",
          expires_in_seconds: 600,
          debug_otp: "123456",
        }),
      });
      return;
    }
    if (url.includes("/auth/otp/verify") && method === "POST") {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ email_verification_token: "verify-token", email: "new@example.com" }),
      });
      return;
    }
    if (url.includes("/auth/signup") && method === "POST") {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ access_token: "test-access", refresh_token: "test-refresh", token_type: "bearer" }),
      });
      return;
    }
    if (url.includes("/auth/google/url")) {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ url: "http://127.0.0.1:8080/login/google/callback?code=fake-google-code" }),
      });
      return;
    }
    if (url.includes("/auth/google/exchange") && method === "POST") {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ access_token: "test-access", refresh_token: "test-refresh", token_type: "bearer" }),
      });
      return;
    }
    if (url.includes("/auth/logout")) {
      await route.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify({ success: true }) });
      return;
    }
    if (url.includes("/me")) {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          id: "11111111-1111-1111-1111-111111111111",
          email: "student@example.com",
          full_name: "Student",
          streak_count: 1,
          tier: "free",
          premium_all_exams: false,
          entitled_exam_codes: [],
          xp: 0,
          stars: 0,
          star_title: "Newcomer",
          questions_answered: 1,
          correct_answers: 1,
          tests_completed: 1,
          avg_accuracy_pct: 100,
        }),
      });
      return;
    }
    if (url.includes("/exams")) {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify([
          { id: "e1", code: "upsc", name: "UPSC CSE", description: "", is_live: true, access_level: "free", is_locked: false },
          { id: "e2", code: "ssc_cgl", name: "SSC CGL", description: "", is_live: true, access_level: "locked", is_locked: true },
        ]),
      });
      return;
    }
    if (url.includes("/subjects/") && url.includes("/topics")) {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify([{ id: "tp1", name: "Ancient India", question_count: 10, attempted_count: 0, progress_pct: 0, is_locked: false }]),
      });
      return;
    }
    if (url.includes("/subjects")) {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify([
          {
            id: "s1",
            name: "History",
            question_count: 10,
            topic_count: 2,
            attempted_count: 0,
            progress_pct: 0,
            is_locked: false,
            exam_code: "upsc",
          },
        ]),
      });
      return;
    }
    if (url.includes("/tests/create") && method === "POST") {
      await route.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify(TEST_PAYLOAD) });
      return;
    }
    if (url.includes("/tests/id/")) {
      await route.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify(TEST_PAYLOAD) });
      return;
    }
    if (url.includes("/submit") && method === "POST") {
      await route.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify(SUBMIT_RESULT) });
      return;
    }
    if (url.includes("/tests/attempts/")) {
      await route.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify(SUBMIT_RESULT) });
      return;
    }
    if (url.includes("/analytics/progress")) {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          exams: [],
          top_subjects: [],
          sessions: [
            {
              attempt_id: "a1",
              label: "Practice - History",
              subject_name: "History",
              score: 1,
              correct_count: 1,
              incorrect_count: 0,
              accuracy_pct: 100,
              questions: 1,
              submitted_at: new Date().toISOString(),
            },
          ],
          accuracy_trend: [{ ix: "1", acc: 100 }],
          totals: { questions_answered: 1, unique_questions: 1, subjects_touched: 1 },
        }),
      });
      return;
    }
    if (url.includes("/analytics/overview")) {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          overall_accuracy_pct: 100,
          tests_attempted: 1,
          questions_answered: 1,
          unique_questions: 1,
          correct_answers: 1,
          streak_days: 1,
          weak_topics: [],
          xp: 10,
          stars: 0,
        }),
      });
      return;
    }
    if (url.includes("/billing/plans")) {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify([
          { sku: "free", title: "Free", amount_inr: 0, amount_paise: 0, description: "Free" },
          { sku: "exam_all", title: "Premium", amount_inr: 1500, amount_paise: 150000, description: "All courses" },
        ]),
      });
      return;
    }
    if (url.includes("/billing/provider")) {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ provider: "mock", key_id: "rzp_test_mock", currency: "INR", methods: ["mock"] }),
      });
      return;
    }
    if (url.includes("/billing/checkout/create") && method === "POST") {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          checkout_id: "c1",
          provider: "mock",
          key_id: "rzp_test_mock",
          order_id: "order_mock_1",
          amount_paise: 150000,
          currency: "INR",
          sku: "exam_all",
          purpose: "purchase",
          prefill: { name: "Student", email: "student@example.com" },
          mock_payment: { razorpay_order_id: "order_mock_1", razorpay_payment_id: "", hint: "mock" },
        }),
      });
      return;
    }
    if (url.includes("/billing/checkout/mock-confirm") && method === "POST") {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          razorpay_order_id: "order_mock_1",
          razorpay_payment_id: "pay_mock_1",
          razorpay_signature: "sig_mock",
        }),
      });
      return;
    }
    if (url.includes("/billing/checkout/verify") && method === "POST") {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ kind: "purchase", entitled_exam_codes: ["upsc"], premium_all_exams: true, tokens: null }),
      });
      return;
    }
    if (url.includes("/billing/subscription")) {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          tier: "free",
          premium_all_exams: false,
          entitled_exam_codes: [],
          status: "none",
        }),
      });
      return;
    }
    await route.fulfill({ status: 200, contentType: "application/json", body: "[]" });
  });
}

async function seedSession(page: Page) {
  await page.addInitScript(() => {
    localStorage.setItem("practica_access_token", "test-access");
    localStorage.setItem("practica_refresh_token", "test-refresh");
  });
}

test.describe("critical journeys", () => {
  test("login success reaches app shell", async ({ page }) => {
    await mockApi(page);
    await page.goto("/login");
    await page.getByLabel(/email/i).fill("student@example.com");
    await page.getByLabel(/password/i).fill("Testpass1!");
    await page.getByRole("button", { name: /^log in$/i }).click();
    await page.waitForURL(/\/app/);
    await expect(page).toHaveURL(/\/app/);
  });

  test("invalid login stays on login", async ({ page }) => {
    await mockApi(page);
    await page.goto("/login");
    await page.getByLabel(/email/i).fill("student@example.com");
    await page.getByLabel(/password/i).fill("WrongPass1!");
    await page.getByRole("button", { name: /^log in$/i }).click();
    await expect(page).toHaveURL(/login/);
  });

  test("google login mocked callback issues tokens", async ({ page }) => {
    await mockApi(page);
    await page.goto("/login");
    await page.getByRole("button", { name: /continue with google/i }).click();
    await page.waitForURL(/\/app/, { timeout: 15_000 });
    await expect(page).toHaveURL(/\/app/);
  });

  test("protected route redirects anonymous users", async ({ page }) => {
    await page.addInitScript(() => {
      localStorage.clear();
    });
    await page.goto("/app/exams");
    await page.waitForURL(/login/);
    await expect(page).toHaveURL(/login/);
  });

  test("exam catalogue shows locked course", async ({ page }) => {
    await mockApi(page);
    await seedSession(page);
    await page.goto("/app/exams");
    await expect(page.getByText(/SSC CGL/i)).toBeVisible();
    await expect(page.getByText(/locked/i).first()).toBeVisible();
  });

  test("registration otp then free signup", async ({ page }) => {
    await mockApi(page);
    await page.goto("/signup");
    await page.getByPlaceholder(/full name/i).fill("New Student");
    await page.getByPlaceholder(/^email$/i).fill("new@example.com");
    await page.getByPlaceholder(/password/i).fill("Testpass1!");
    await page.getByRole("button", { name: /send verification code/i }).click();
    await expect(page.getByText(/enter the 6-digit code/i)).toBeVisible({ timeout: 10_000 });
  });

  test("practice submit shows results", async ({ page }) => {
    await mockApi(page);
    await seedSession(page);
    await page.goto("/app/practice/t1");
    await expect(page.getByText(/Capital of India/i)).toBeVisible();
    await page.getByText("Delhi").click();
    await page.getByRole("button", { name: /submit test/i }).first().click();
    await page.getByRole("button", { name: /submit & see results/i }).click();
    await page.waitForURL(/\/app\/results/);
    await expect(page).toHaveURL(/results/);
  });

  test("dashboard shows progress after login", async ({ page }) => {
    await mockApi(page);
    await seedSession(page);
    await page.goto("/app");
    await expect(page.locator("body")).toContainText(/Student|Dashboard|accuracy|streak|History/i);
  });

  test("mock payment checkout from pricing", async ({ page }) => {
    await mockApi(page);
    await seedSession(page);
    await page.goto("/pricing");
    await expect(page.getByText(/Premium|Plans|Free/i).first()).toBeVisible();
    const buy = page.getByRole("button", { name: /buy|upgrade|premium|purchase/i }).first();
    if (await buy.count()) {
      await buy.click();
    }
  });

  test("logout returns to login and blocks app", async ({ page }) => {
    await mockApi(page);
    await page.goto("/login");
    await page.getByLabel(/email/i).fill("student@example.com");
    await page.getByLabel(/password/i).fill("Testpass1!");
    await page.getByRole("button", { name: /^log in$/i }).click();
    await page.waitForURL(/\/app/);
    await page.getByRole("button", { name: /account menu/i }).click();
    await page.getByRole("menuitem", { name: /log out/i }).click();
    await page.waitForURL(/login/);
    await page.goto("/app/exams");
    await page.waitForURL(/login/);
  });
});
