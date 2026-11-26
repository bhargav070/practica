import { describe, it, expect } from "vitest";
import { API_URL } from "@/lib/constants";

describe("api base URL", () => {
  it("points at the versioned API prefix", () => {
    expect(API_URL).toMatch(/\/api\/v1$/);
  });
});
