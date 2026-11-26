import { describe, it, expect, beforeEach } from "vitest";
import { persistTokens, readStoredTokens, attachAuth, api } from "./api";
import { LS_ACCESS, LS_REFRESH } from "./constants";

describe("token persistence", () => {
  beforeEach(() => {
    localStorage.clear();
    attachAuth(null);
  });

  it("stores and reads JWT pair", () => {
    persistTokens("access-1", "refresh-1");
    expect(localStorage.getItem(LS_ACCESS)).toBe("access-1");
    expect(localStorage.getItem(LS_REFRESH)).toBe("refresh-1");
    const stored = readStoredTokens();
    expect(stored.access).toBe("access-1");
    expect(api.defaults.headers.common.Authorization).toBe("Bearer access-1");
  });

  it("clears tokens on logout-style persist", () => {
    persistTokens("a", "r");
    persistTokens(null, null);
    expect(localStorage.getItem(LS_ACCESS)).toBeNull();
    expect(api.defaults.headers.common.Authorization).toBe("");
  });
});
