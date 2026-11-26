import { lazy, Suspense } from "react";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { createBrowserRouter, Navigate, RouterProvider } from "react-router-dom";
import { Toaster as Sonner } from "@/components/ui/sonner";
import { Toaster } from "@/components/ui/toaster";
import { TooltipProvider } from "@/components/ui/tooltip";
import ProtectedRoute from "@/components/practica/ProtectedRoute";

import Landing from "./pages/Landing";
import Login from "./pages/Login";
import Signup from "./pages/Signup";
import NotFound from "./pages/NotFound";
import AdminPage from "./pages/Admin";

const LoginGoogleCallback = lazy(() => import("./pages/LoginGoogleCallback"));
const Pricing = lazy(() => import("./pages/Pricing"));
const AppShell = lazy(() => import("./components/practica/AppShell"));
const Dashboard = lazy(() => import("./pages/app/Dashboard"));
const Exams = lazy(() => import("./pages/app/Exams"));
const Subjects = lazy(() => import("./pages/app/Subjects"));
const Topics = lazy(() => import("./pages/app/Topics"));
const Practice = lazy(() => import("./pages/app/Practice"));
const Results = lazy(() => import("./pages/app/Results"));
const Analytics = lazy(() => import("./pages/app/Analytics"));
const MockTests = lazy(() => import("./pages/app/MockTests"));
const Notes = lazy(() => import("./pages/app/Notes"));
const NotesHub = lazy(() => import("./pages/app/NotesHub"));
const Profile = lazy(() => import("./pages/app/Profile"));
const TargetPractice = lazy(() => import("./pages/app/TargetPractice"));
const GkJourney = lazy(() => import("./pages/app/GkJourney"));
const CurrentAffairsPage = lazy(() => import("./pages/app/CurrentAffairs"));

const queryClient = new QueryClient({ defaultOptions: { queries: { staleTime: 30_000, retry: 1 } } });

function RouteFallback() {
  return (
    <div className="flex min-h-[40vh] items-center justify-center text-sm text-muted-foreground">Loading…</div>
  );
}

const router = createBrowserRouter([
  { path: "/", element: <Landing /> },
  { path: "/login", element: <Login /> },
  { path: "/signup", element: <Signup /> },
  { path: "/login/google/callback", element: <LoginGoogleCallback /> },
  { path: "/pricing", element: <Pricing /> },
  { path: "/admin", element: <AdminPage /> },
  {
    path: "/app",
    element: (
      <ProtectedRoute>
        <AppShell />
      </ProtectedRoute>
    ),
    children: [
      { index: true, element: <Dashboard /> },
      { path: "practice/:testId", element: <Practice /> },
      { path: "subjects", element: <Subjects /> },
      { path: "subjects/:subjectId", element: <Topics /> },
      { path: "subjects/:subjectId/notes", element: <Notes /> },
      { path: "subjects/:subjectId/notes/:topicId", element: <Notes /> },
      { path: "notes", element: <NotesHub /> },
      { path: "gk", element: <GkJourney /> },
      { path: "current-affairs", element: <CurrentAffairsPage /> },
      { path: "mock-tests", element: <MockTests /> },
      { path: "target-practice", element: <TargetPractice /> },
      { path: "analytics", element: <Analytics /> },
      { path: "exams", element: <Exams /> },
      { path: "results/:attemptId", element: <Results /> },
      { path: "profile", element: <Profile /> },
      { path: "progress", element: <Navigate to="/app" replace /> },
    ],
  },
  { path: "*", element: <NotFound /> },
]);

const App = () => (
  <QueryClientProvider client={queryClient}>
    <TooltipProvider>
      <Toaster />
      <Sonner />
      <Suspense fallback={<RouteFallback />}>
        <RouterProvider router={router} />
      </Suspense>
    </TooltipProvider>
  </QueryClientProvider>
);

export default App;
