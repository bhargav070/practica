import { Navigate, useLocation } from "react-router-dom";
import { useAuth } from "@/context/auth-context";

export default function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const { accessToken, loading } = useAuth();
  const loc = useLocation();

  if (loading) {
    return <div className="flex min-h-[40vh] items-center justify-center text-sm text-muted-foreground">Checking session…</div>;
  }
  if (!accessToken) {
    return <Navigate to="/login" replace state={{ from: loc.pathname }} />;
  }
  return children;
}
