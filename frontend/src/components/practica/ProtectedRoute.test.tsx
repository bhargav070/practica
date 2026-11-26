import { describe, it, expect, vi } from "vitest";
import { render, screen } from "@testing-library/react";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import ProtectedRoute from "./ProtectedRoute";

vi.mock("@/context/auth-context", () => ({
  useAuth: () => mockAuth,
}));

let mockAuth: { accessToken: string | null; loading: boolean };

describe("ProtectedRoute", () => {
  it("shows session check while loading", () => {
    mockAuth = { accessToken: null, loading: true };
    render(
      <MemoryRouter>
        <ProtectedRoute>
          <div>secret</div>
        </ProtectedRoute>
      </MemoryRouter>
    );
    expect(screen.getByText(/Checking session/i)).toBeInTheDocument();
  });

  it("redirects anonymous users to login", () => {
    mockAuth = { accessToken: null, loading: false };
    render(
      <MemoryRouter initialEntries={["/app"]}>
        <Routes>
          <Route path="/login" element={<div>login-page</div>} />
          <Route
            path="/app"
            element={
              <ProtectedRoute>
                <div>secret</div>
              </ProtectedRoute>
            }
          />
        </Routes>
      </MemoryRouter>
    );
    expect(screen.getByText("login-page")).toBeInTheDocument();
  });

  it("renders children when a token exists", () => {
    mockAuth = { accessToken: "jwt", loading: false };
    render(
      <MemoryRouter>
        <ProtectedRoute>
          <div>secret</div>
        </ProtectedRoute>
      </MemoryRouter>
    );
    expect(screen.getByText("secret")).toBeInTheDocument();
  });
});
