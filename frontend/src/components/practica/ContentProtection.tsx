import { type ReactNode, useEffect } from "react";

/**
 * Deters casual copy / context menu inside the exam surface.
 * Screenshots and OS capture cannot be fully blocked in a browser; combine with watermarking/legal terms server-side if needed.
 */
export default function ContentProtection({ children, className }: { children: ReactNode; className?: string }) {
  useEffect(() => {
    const block = (e: Event) => e.preventDefault();
    document.addEventListener("copy", block);
    document.addEventListener("cut", block);
    document.addEventListener("contextmenu", block);
    return () => {
      document.removeEventListener("copy", block);
      document.removeEventListener("cut", block);
      document.removeEventListener("contextmenu", block);
    };
  }, []);

  return (
    <div className={[className, "select-none"].filter(Boolean).join(" ")} style={{ WebkitUserSelect: "none" as const }}>
      {children}
    </div>
  );
}
