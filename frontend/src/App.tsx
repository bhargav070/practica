import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { createBrowserRouter, Navigate, RouterProvider } from "react-router-dom";
import { Toaster as Sonner } from "@/components/ui/sonner";
import { Toaster } from "@/components/ui/toaster";
import { TooltipProvider } from "@/components/ui/tooltip";
import ProtectedRoute from "@/components/practica/ProtectedRoute";

import Landing from "./pages/Landing";
import Login from "./pages/Login";
import Signup from "./pages/Signup";
import LoginGoogleCallback from "./pages/LoginGoogleCallback";
import Pricing from "./pages/Pricing";
import NotFound from "./pages/NotFound";

import AppShell from "./components/practica/AppShell";
import Dashboard from "./pages/app/Dashboard";
import Exams from "./pages/app/Exams";
import Subjects from "./pages/app/Subjects";
import Topics from "./pages/app/Topics";
import Practice from "./pages/app/Practice";
import Results from "./pages/app/Results";
import Analytics from "./pages/app/Analytics";
import MockTests from "./pages/app/MockTests";
import Notes from "./pages/app/Notes";
import NotesHub from "./pages/app/NotesHub";
import Profile from "./pages/app/Profile";
import TargetPractice from "./pages/app/TargetPractice";
import GkJourney from "./pages/app/GkJourney";
import CurrentAffairsPage from "./pages/app/CurrentAffairs";

const queryClient = new QueryClient({ defaultOptions: { queries: { staleTime: 30_000, retry: 1 } } });

const router = createBrowserRouter([
  { path: "/", element: <Landing /> },
  { path: "/login", element: <Login /> },
  { path: "/signup", element: <Signup /> },
  { path: "/login/google/callback", element: <LoginGoogleCallback /> },
  { path: "/pricing", element: <Pricing /> },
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
      <RouterProvider router={router} />
    </TooltipProvider>
  </QueryClientProvider>
);

export default App;
