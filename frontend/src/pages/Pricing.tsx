import Navbar from "@/components/practica/Navbar";
import { Check } from "lucide-react";
import { Link } from "react-router-dom";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { toast } from "sonner";
import { api } from "@/lib/api";
import { openRazorpayCheckout } from "@/lib/razorpay";
import type { CheckoutCreateResponse, CheckoutVerifyResponse, PlanItem, SubscriptionState } from "@/types/api";
import { useAuth } from "@/context/auth-context";
import { useSelectedExam } from "@/hooks/useSelectedExam";
import { useLiveExams } from "@/hooks/useExams";
import { cn } from "@/lib/utils";

export default function Pricing() {
  const { accessToken, user } = useAuth();
  const { examCode, setExamCode } = useSelectedExam();
  const { data: liveExams = [] } = useLiveExams();
  const qc = useQueryClient();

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

  const { data: sub } = useQuery({
    queryKey: ["billing", "subscription"],
    queryFn: async () => {
      const { data } = await api.get<SubscriptionState>("/billing/subscription");
      return data;
    },
    enabled: Boolean(accessToken),
  });

  const purchase = useMutation({
    mutationFn: async (payload: { sku: "exam_single" | "exam_all"; exam_code?: string; title?: string }) => {
      const { data: checkout } = await api.post<CheckoutCreateResponse>("/billing/checkout/create", {
        purpose: "purchase",
        sku: payload.sku,
        exam_code: payload.exam_code,
      });

      let orderId = checkout.order_id;
      let paymentId = "";
      let signature = "";

      if (checkout.provider === "mock") {
        const { data: mockPay } = await api.post<{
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
          description: payload.title || "Practica catalogue",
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
      return data;
    },
    onSuccess: (d) => {
      void qc.invalidateQueries({ queryKey: ["billing"] });
      void qc.invalidateQueries({ queryKey: ["subjects"] });
      void qc.invalidateQueries({ queryKey: ["exams"] });
      toast.success(`Updated — ${d.sku} (${d.status})`);
    },
    onError: (e: unknown) => {
      const detail = (e as { response?: { data?: { detail?: string } }; message?: string }).response?.data?.detail;
      toast.error(typeof detail === "string" ? detail : (e as { message?: string }).message || "Purchase failed");
    },
  });

  const isMock = (providerInfo?.provider || "mock") === "mock";

  return (
    <div className="min-h-screen bg-background">
      <Navbar />
      <section className="mx-auto max-w-[1400px] px-4 py-20 md:px-6">
        <div className="mx-auto max-w-2xl text-center">
          <div className="text-[12px] font-medium uppercase tracking-wider text-primary">Pricing</div>
          <h1 className="mt-2 text-4xl font-semibold tracking-tight md:text-5xl">Plans that scale with you</h1>
          <p className="mt-3 text-muted-foreground">
            Free to start. ₹500 per course. ₹1500 for Premium (all courses). Payments via{" "}
            {isMock ? "mock gateway (dev)" : "Razorpay (UPI / card)"}.
          </p>
          {user ? (
            <p className="mt-3 text-[13px] text-muted-foreground">
              Signed in as <span className="font-medium text-foreground">{user.email}</span>
            </p>
          ) : null}
          {sub ? (
            <p className="mt-3 font-mono text-[12px] text-muted-foreground">
              Current: {sub.tier || sub.sku} · all_exams={String(sub.premium_all_exams)} · codes=[
              {sub.entitled_exam_codes.join(", ")}]
            </p>
          ) : null}
        </div>

        <div className="mt-12 grid gap-4 lg:grid-cols-3">
          {plans.map((p) => {
            const isFree = p.sku === "free";
            const isPaidSku = p.sku === "exam_single" || p.sku === "exam_all";
            return (
              <div
                key={p.sku}
                className={cn(
                  "rounded-xl border border-border bg-card p-6",
                  p.sku === "exam_all" && "border-primary/40 ring-1 ring-primary/20",
                )}
              >
                <h3 className="text-[15px] font-semibold">{p.title}</h3>
                <div className="mt-4 flex items-baseline gap-1">
                  <span className="font-mono text-4xl font-semibold">₹{p.amount_inr}</span>
                  {p.sku === "exam_single" ? (
                    <span className="text-[12px] text-muted-foreground">/ course</span>
                  ) : null}
                </div>
                <p className="mt-2 text-[13px] text-muted-foreground">{p.description}</p>
                {p.sku === "exam_single" && liveExams.length > 0 ? (
                  <label className="mt-3 block text-[12px] text-muted-foreground">
                    Course
                    <select
                      value={examCode}
                      onChange={(ev) => setExamCode(ev.target.value)}
                      className="mt-1 w-full rounded-md border border-input bg-background px-3 py-2 text-[13px] text-foreground"
                    >
                      {liveExams.map((exam) => (
                        <option key={exam.code} value={exam.code}>
                          {exam.name} ({exam.code})
                        </option>
                      ))}
                    </select>
                  </label>
                ) : null}
                {isFree ? (
                  accessToken ? (
                    <div className="mt-5 block w-full rounded-md border border-border px-3 py-2 text-center text-[13px] text-muted-foreground">
                      Your free tier is active after signup
                    </div>
                  ) : (
                    <Link
                      to="/signup"
                      className="mt-5 block w-full rounded-md bg-primary px-3 py-2 text-center text-[13px] font-semibold text-primary-foreground hover:bg-primary/90"
                    >
                      Start free
                    </Link>
                  )
                ) : accessToken && isPaidSku ? (
                  <button
                    type="button"
                    disabled={purchase.isPending}
                    onClick={() =>
                      purchase.mutate({
                        sku: p.sku as "exam_single" | "exam_all",
                        exam_code: p.sku === "exam_single" ? examCode : undefined,
                        title: p.title,
                      })
                    }
                    className="mt-5 block w-full rounded-md bg-primary px-3 py-2 text-center text-[13px] font-semibold text-primary-foreground hover:bg-primary/90 disabled:opacity-60"
                  >
                    {purchase.isPending
                      ? "Processing…"
                      : isMock
                        ? `Purchase (mock) · ${p.sku}`
                        : `Pay · ${p.sku === "exam_single" ? examCode : "all"}`}
                  </button>
                ) : (
                  <Link
                    to="/signup"
                    className="mt-5 block w-full rounded-md border border-border px-3 py-2 text-center text-[13px] font-semibold hover:bg-secondary"
                  >
                    Sign in to purchase
                  </Link>
                )}
                <ul className="mt-6 space-y-2.5">
                  {isFree ? (
                    <>
                      <li className="flex items-start gap-2 text-[13px]">
                        <Check className="mt-0.5 h-3.5 w-3.5 shrink-0 text-primary" />2 subjects · top 3 chapters
                      </li>
                      <li className="flex items-start gap-2 text-[13px]">
                        <Check className="mt-0.5 h-3.5 w-3.5 shrink-0 text-primary" />1 mock test · notes for all
                      </li>
                      <li className="flex items-start gap-2 text-[13px]">
                        <Check className="mt-0.5 h-3.5 w-3.5 shrink-0 text-primary" />
                        Create mission plans (sets locked)
                      </li>
                    </>
                  ) : (
                    <>
                      <li className="flex items-start gap-2 text-[13px]">
                        <Check className="mt-0.5 h-3.5 w-3.5 shrink-0 text-primary" />
                        Full subject & chapter catalogue
                      </li>
                      <li className="flex items-start gap-2 text-[13px]">
                        <Check className="mt-0.5 h-3.5 w-3.5 shrink-0 text-primary" />
                        Unlimited practice, mocks & mission sets
                      </li>
                      <li className="flex items-start gap-2 text-[13px]">
                        <Check className="mt-0.5 h-3.5 w-3.5 shrink-0 text-primary" />
                        Notes included (also free for everyone)
                      </li>
                    </>
                  )}
                </ul>
              </div>
            );
          })}
        </div>
      </section>
    </div>
  );
}
