import { Navigate } from "react-router-dom";

/** Scoreboard merged into Dashboard — keep old URL working. */
export default function Analytics() {
  return <Navigate to="/app" replace />;
}
