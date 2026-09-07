import { useCallback, useEffect, useRef, useState } from "react";
import { useBlocker, useNavigate } from "react-router-dom";

type LeaveGuardOptions = {
  /** When true, leaving the page requires confirmation. */
  active: boolean;
  /** Where to send the user after they abandon (no submit / no results). */
  abandonTo?: string;
};

/**
 * Blocks in-app navigation + tab close while a timed test/practice is open.
 * Stay keeps the session; Abandon navigates away without submitting.
 */
export function useLeaveTestGuard({ active, abandonTo = "/app" }: LeaveGuardOptions) {
  const navigate = useNavigate();
  const allowLeaveRef = useRef(false);
  const [dialogOpen, setDialogOpen] = useState(false);

  const blocker = useBlocker(({ currentLocation, nextLocation }) => {
    if (!active || allowLeaveRef.current) return false;
    return currentLocation.pathname !== nextLocation.pathname || currentLocation.search !== nextLocation.search;
  });

  useEffect(() => {
    if (blocker.state === "blocked") setDialogOpen(true);
  }, [blocker.state]);

  useEffect(() => {
    if (!active) return;
    const onBeforeUnload = (e: BeforeUnloadEvent) => {
      if (allowLeaveRef.current) return;
      e.preventDefault();
      e.returnValue = "";
    };
    window.addEventListener("beforeunload", onBeforeUnload);
    return () => window.removeEventListener("beforeunload", onBeforeUnload);
  }, [active]);

  const stay = useCallback(() => {
    setDialogOpen(false);
    if (blocker.state === "blocked") blocker.reset?.();
  }, [blocker]);

  const abandon = useCallback(() => {
    allowLeaveRef.current = true;
    setDialogOpen(false);
    if (blocker.state === "blocked") {
      blocker.proceed?.();
      return;
    }
    navigate(abandonTo, { replace: true });
  }, [abandonTo, blocker, navigate]);

  /** Call before programmatic navigate after a successful submit. */
  const allowNextNavigation = useCallback(() => {
    allowLeaveRef.current = true;
  }, []);

  return {
    leaveDialogOpen: dialogOpen,
    stay,
    abandon,
    allowNextNavigation,
  };
}
