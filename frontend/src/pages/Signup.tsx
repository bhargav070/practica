import { Link, useNavigate } from "react-router-dom";
import { Logo } from "@/components/practica/Navbar";
import AuthShowcase from "@/components/practica/AuthShowcase";
import { useState } from "react";
import { toast } from "sonner";
import { useQuery } from "@tanstack/react-query";
import { Check, Shield } from "lucide-react";
import axios from "axios";
import { api } from "@/lib/api";
import { API_URL } from "@/lib/constants";
import { openRazorpayCheckout } from "@/lib/razorpay";
import { useAuth } from "@/context/auth-context";
import type { CheckoutCreateResponse, CheckoutVerifyResponse, ExamDto, PlanItem, TokenPair } from "@/types/api";
import { cn } from "@/lib/utils";
import { InputOTP, InputOTPGroup, InputOTPSlot } from "@/components/ui/input-otp";

type Step = "account" | "otp" | "plan" | "pay";
type PaidSku = "exam_single" | "exam_all";
type PlanSku = "free" | PaidSku;

export default function Signup() {
  const nav = useNavigate();
  const { setTokens } = useAuth();
  const [step, setStep] = useState<Step>("account");
  const [loading, setLoading] = useState(false);
  const [full_name, setFullName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [otp, setOtp] = useState("");
  const [emailVerificationToken, setEmailVerificationToken] = useState("");
  const [sku, setSku] = useState<PlanSku>("free");
  const [examCode, setExamCode] = useState("upsc");

  const googleRedirectUri = `${window.location.origin}/login/google/callback`;

  const { data: plans = [] } = useQuery({
    queryKey: ["billing", "plans"],
    queryFn: async () => {
      const { data } = await api.get<PlanItem[]>("/billing/plans");
      return data;
    },
  });

  const { data: providerInfo } = useQuery({
    queryKey: ["billing", "provider"],
    queryFn: async () => {
      const { data } = await api.get<{ provider: string }>("/billing/provider");
      return data;
    },
  });

  const { data: exams = [] } = useQuery({
    queryKey: ["exams", "public"],
    queryFn: async () => {
      const { data } = await api.get<ExamDto[]>("/exams");
      return data.filter((e) => e.is_live);
    },
  });

  const selectedPlan = plans.find((p) => p.sku === sku);
  const isMock = (providerInfo?.provider || "mock") === "mock";
  const stepIndex = step === "account" ? 1 : step === "otp" ? 2 : step === "plan" ? 3 : 4;

  async function startGoogle() {
    setLoading(true);
    try {
      const { data } = await axios.get<{ url: string }>(`${API_URL}/auth/google/url`, {
        params: { redirect_uri: googleRedirectUri },
      });
      window.location.href = data.url;
    } catch {
      toast.error("Google signup not configured. Add GOOGLE_OAUTH_* keys on the API.");
      setLoading(false);
    }
  }

  async function sendOtp() {
    setLoading(true);
    try {
      const { data } = await api.post<{ message: string; debug_otp?: string | null }>("/auth/otp/send", {
        email,
        purpose: "signup",
      });
      toast.success(data.message || "OTP sent");
      if (data.debug_otp) {
        toast.message("Dev OTP", { description: data.debug_otp });
        setOtp(data.debug_otp);
      }
      setStep("otp");
    } catch (e: unknown) {
      const detail = (e as { response?: { data?: { detail?: string } } }).response?.data?.detail;
      toast.error(typeof detail === "string" ? detail : "Could not send OTP");
    } finally {
      setLoading(false);
    }
  }

  async function verifyOtp() {
    setLoading(true);
    try {
      const { data } = await api.post<{ email_verification_token: string }>("/auth/otp/verify", {
        email,
        otp,
        purpose: "signup",
      });
      setEmailVerificationToken(data.email_verification_token);
      toast.success("Email verified");
      setStep("plan");
    } catch (e: unknown) {
      const detail = (e as { response?: { data?: { detail?: string } } }).response?.data?.detail;
      toast.error(typeof detail === "string" ? detail : "Invalid OTP");
    } finally {
      setLoading(false);
    }
  }

  async function completeFreeSignup() {
    setLoading(true);
    try {
      const { data } = await api.post<TokenPair>("/auth/signup", {
        email,
        full_name,
        password,
        email_verification_token: emailVerificationToken,
      });
      setTokens(data);
      toast.success("Welcome to Practica — free plan ready");
      nav("/app", { replace: true });
    } catch (e: unknown) {
      const detail = (e as { response?: { data?: { detail?: string } } }).response?.data?.detail;
      toast.error(typeof detail === "string" ? detail : "Signup failed");
    } finally {
      setLoading(false);
    }
  }

  async function completePaidSignup() {
    setLoading(true);
    try {
      const paidSku = sku as PaidSku;
      const { data: checkout } = await api.post<CheckoutCreateResponse>("/billing/checkout/create", {
        purpose: "signup",
        email,
        full_name,
        password,
        email_verification_token: emailVerificationToken,
        sku: paidSku,
        exam_code: paidSku === "exam_single" ? examCode : undefined,
      });

      let orderId = checkout.order_id;
      let paymentId = "";
      let signature = "";

      if (checkout.provider === "mock") {
        const { data: mockPay } = await api.post<{
          checkout_id: string;
          razorpay_order_id: string;
          razorpay_payment_id: string;
          razorpay_signature: string;
        }>("/billing/checkout/mock-confirm", { checkout_id: checkout.checkout_id });
        orderId = mockPay.razorpay_order_id;
        paymentId = mockPay.razorpay_payment_id;
        signature = mockPay.razorpay_signature;
      } else {
        const paid = await openRazorpayCheckout({
          keyId: checkout.key_id,
          orderId: checkout.order_id,
          amountPaise: checkout.amount_paise,
          currency: checkout.currency,
          description: selectedPlan?.title || "Practica catalogue",
          prefill: checkout.prefill,
        });
        orderId = paid.razorpay_order_id;
        paymentId = paid.razorpay_payment_id;
        signature = paid.razorpay_signature;
      }

      const { data } = await api.post<CheckoutVerifyResponse>("/billing/checkout/verify", {
        checkout_id: checkout.checkout_id,
        razorpay_order_id: orderId,
        razorpay_payment_id: paymentId,
        razorpay_signature: signature,
      });

      if (!data.access_token || !data.refresh_token) {
        throw new Error("Missing tokens after payment");
      }
      setTokens({
        access_token: data.access_token,
        refresh_token: data.refresh_token,
        token_type: data.token_type || "bearer",
      });
      toast.success("Payment successful — account ready");
      nav("/app", { replace: true });
    } catch (e: unknown) {
      const detail = (e as { response?: { data?: { detail?: string } }; message?: string }).response?.data?.detail;
      const msg =
        typeof detail === "string"
          ? detail
          : (e as { message?: string }).message === "Payment cancelled"
            ? "Payment cancelled"
            : "Payment or signup failed";
      toast.error(msg);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="grid min-h-screen lg:grid-cols-2">
      <AuthShowcase
        headline="Verify your email, pick a plan, start practicing."
        sub="Free tier included. Upgrade anytime for full course access via Razorpay."
      />

      <div className="flex items-center justify-center bg-background p-6">
        <div className="w-full max-w-md space-y-5">
          <div className="lg:hidden">
            <Logo />
          </div>

          <div>
            <h1 className="text-2xl font-semibold tracking-tight">Create your account</h1>
            <p className="mt-1 text-[13px] text-muted-foreground">
              Step {stepIndex} of 4 —{" "}
              {step === "account"
                ? "Your details"
                : step === "otp"
                  ? "Verify email"
                  : step === "plan"
                    ? "Choose a plan"
                    : "Pay securely"}
            </p>
            <div className="mt-3 flex gap-1.5">
              {(["account", "otp", "plan", "pay"] as Step[]).map((s, i) => (
                <div
                  key={s}
                  className={cn("h-1 flex-1 rounded-full", i < stepIndex ? "bg-primary" : "bg-secondary")}
                />
              ))}
            </div>
          </div>

          {step === "account" ? (
            <>
              <button
                type="button"
                onClick={() => void startGoogle()}
                disabled={loading}
                className="flex w-full items-center justify-center gap-2 rounded-md border border-border bg-card px-3 py-2.5 text-[13px] font-medium hover:bg-secondary disabled:opacity-60"
              >
                Continue with Google
              </button>
              <div className="relative text-center text-[11px] text-muted-foreground">
                <span className="bg-background px-2">or email</span>
                <hr className="absolute left-0 right-0 top-1/2 -z-10 border-border" />
              </div>
              <form
                onSubmit={(e) => {
                  e.preventDefault();
                  void sendOtp();
                }}
                className="space-y-3"
              >
                <input
                  placeholder="Full name"
                  required
                  value={full_name}
                  onChange={(e) => setFullName(e.target.value)}
                  className="w-full rounded-md border border-input bg-background px-3 py-2 text-[13px] outline-none focus:border-primary focus:ring-2 focus:ring-primary/30"
                />
                <input
                  type="email"
                  required
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  placeholder="Email"
                  className="w-full rounded-md border border-input bg-background px-3 py-2 text-[13px] outline-none focus:border-primary focus:ring-2 focus:ring-primary/30"
                />
                <input
                  type="password"
                  required
                  minLength={8}
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  placeholder="Password (min 8)"
                  className="w-full rounded-md border border-input bg-background px-3 py-2 text-[13px] outline-none focus:border-primary focus:ring-2 focus:ring-primary/30"
                />
                <button
                  disabled={loading}
                  className="w-full rounded-md bg-primary px-3 py-2.5 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90 disabled:opacity-60"
                >
                  {loading ? "Sending OTP…" : "Send verification code"}
                </button>
              </form>
            </>
          ) : null}

          {step === "otp" ? (
            <div className="space-y-4">
              <p className="text-[13px] text-muted-foreground">
                Enter the 6-digit code sent to <span className="font-medium text-foreground">{email}</span>
              </p>
              <div className="flex justify-center">
                <InputOTP maxLength={6} value={otp} onChange={setOtp}>
                  <InputOTPGroup>
                    {Array.from({ length: 6 }).map((_, i) => (
                      <InputOTPSlot key={i} index={i} />
                    ))}
                  </InputOTPGroup>
                </InputOTP>
              </div>
              <div className="flex gap-2">
                <button
                  type="button"
                  onClick={() => setStep("account")}
                  className="flex-1 rounded-md border border-border px-3 py-2.5 text-[13px] font-medium hover:bg-secondary"
                >
                  Back
                </button>
                <button
                  type="button"
                  disabled={loading || otp.length < 4}
                  onClick={() => void verifyOtp()}
                  className="flex-1 rounded-md bg-primary px-3 py-2.5 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90 disabled:opacity-60"
                >
                  {loading ? "Verifying…" : "Verify email"}
                </button>
              </div>
              <button
                type="button"
                disabled={loading}
                onClick={() => void sendOtp()}
                className="w-full text-center text-[12px] text-muted-foreground hover:text-foreground"
              >
                Resend code
              </button>
            </div>
          ) : null}

          {step === "plan" ? (
            <div className="space-y-4">
              <div className="grid gap-3">
                {(plans.length
                  ? plans
                  : [
                      { sku: "free", title: "Free", amount_inr: 0, description: "Limited practice" },
                      { sku: "exam_single", title: "Paid", amount_inr: 500, description: "One course" },
                      { sku: "exam_all", title: "Premium", amount_inr: 1500, description: "All courses" },
                    ]
                ).map((p) => (
                  <button
                    key={p.sku}
                    type="button"
                    onClick={() => setSku(p.sku as PlanSku)}
                    className={cn(
                      "rounded-lg border p-4 text-left transition-all",
                      sku === p.sku ? "border-primary bg-primary/10 ring-1 ring-primary/30" : "border-border hover:border-primary/40",
                    )}
                  >
                    <div className="flex items-start justify-between gap-2">
                      <div>
                        <div className="text-[14px] font-semibold">{p.title}</div>
                        <p className="mt-1 text-[12px] text-muted-foreground">{p.description}</p>
                      </div>
                      <div className="font-mono text-lg font-semibold">
                        {p.amount_inr === 0 ? "₹0" : `₹${p.amount_inr}`}
                      </div>
                    </div>
                    {sku === p.sku ? (
                      <div className="mt-2 inline-flex items-center gap-1 text-[11px] font-medium text-primary">
                        <Check className="h-3 w-3" /> Selected
                      </div>
                    ) : null}
                  </button>
                ))}
              </div>

              {sku === "exam_single" ? (
                <div>
                  <label className="text-[12px] font-medium text-muted-foreground">Exam catalogue</label>
                  <select
                    value={examCode}
                    onChange={(e) => setExamCode(e.target.value)}
                    className="mt-1 w-full rounded-md border border-input bg-background px-3 py-2 text-[13px]"
                  >
                    {(exams.length ? exams : [{ code: "upsc", name: "UPSC" }]).map((e) => (
                      <option key={e.code} value={e.code}>
                        {e.name} ({e.code})
                      </option>
                    ))}
                  </select>
                </div>
              ) : null}

              <div className="flex gap-2">
                <button
                  type="button"
                  onClick={() => setStep("otp")}
                  className="flex-1 rounded-md border border-border px-3 py-2.5 text-[13px] font-medium hover:bg-secondary"
                >
                  Back
                </button>
                <button
                  type="button"
                  disabled={loading}
                  onClick={() => {
                    if (sku === "free") void completeFreeSignup();
                    else setStep("pay");
                  }}
                  className="flex-1 rounded-md bg-primary px-3 py-2.5 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90 disabled:opacity-60"
                >
                  {loading ? "Creating…" : sku === "free" ? "Start free" : "Continue to pay"}
                </button>
              </div>
            </div>
          ) : null}

          {step === "pay" ? (
            <div className="space-y-4">
              <div className="rounded-lg border border-border bg-card p-3 text-[13px]">
                Paying <span className="font-mono font-semibold">₹{selectedPlan?.amount_inr ?? "—"}</span> for{" "}
                <span className="font-medium">{selectedPlan?.title}</span>
              </div>

              <div className="flex items-start gap-2 rounded-lg border border-border bg-secondary/40 p-3 text-[12px] text-muted-foreground">
                <Shield className="mt-0.5 h-4 w-4 shrink-0 text-primary" />
                <p>
                  {isMock
                    ? "Dev mock gateway — no real charge. Set Razorpay keys on the API to use live/test Checkout."
                    : "Pay with UPI, card, netbanking, or wallet via Razorpay. We never store your card details."}
                </p>
              </div>

              <div className="flex gap-2">
                <button
                  type="button"
                  onClick={() => setStep("plan")}
                  className="flex-1 rounded-md border border-border px-3 py-2.5 text-[13px] font-medium hover:bg-secondary"
                >
                  Back
                </button>
                <button
                  type="button"
                  disabled={loading}
                  onClick={() => void completePaidSignup()}
                  className="flex-1 rounded-md bg-primary px-3 py-2.5 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90 disabled:opacity-60"
                >
                  {loading ? "Processing…" : isMock ? `Pay ₹${selectedPlan?.amount_inr ?? ""} (mock)` : `Pay ₹${selectedPlan?.amount_inr ?? ""}`}
                </button>
              </div>
            </div>
          ) : null}

          <div className="text-center text-[12px] text-muted-foreground">
            Already have an account?{" "}
            <Link to="/login" className="text-foreground hover:text-primary">
              Log in
            </Link>
          </div>
        </div>
      </div>
    </div>
  );
}
