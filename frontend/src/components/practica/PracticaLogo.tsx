import { Link } from "react-router-dom";
import { cn } from "@/lib/utils";

/** Geometric mark: target ring + ascending practice bars forming a P silhouette. */
export function PracticaMark({ className, title }: { className?: string; title?: string }) {
  return (
    <svg
      viewBox="0 0 40 40"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      className={cn("shrink-0", className)}
      role="img"
      aria-label={title ?? "Practica"}
    >
      <title>{title ?? "Practica"}</title>
      <rect width="40" height="40" rx="10" className="fill-primary" />
      {/* soft inner glow ring */}
      <circle cx="20" cy="20" r="13.5" className="stroke-primary-foreground/25" strokeWidth="1.25" />
      <circle cx="20" cy="20" r="9" className="stroke-primary-foreground/40" strokeWidth="1.5" />
      {/* ascending bars — progress / practice */}
      <rect x="12.5" y="22" width="3.2" height="6.5" rx="1" className="fill-primary-foreground/75" />
      <rect x="17.4" y="17.5" width="3.2" height="11" rx="1" className="fill-primary-foreground/90" />
      <rect x="22.3" y="13" width="3.2" height="15.5" rx="1" className="fill-primary-foreground" />
      {/* bullseye */}
      <circle cx="20" cy="20" r="2.4" className="fill-primary-foreground" />
    </svg>
  );
}

export function Logo({ className, to = "/", showWordmark = true }: { className?: string; to?: string; showWordmark?: boolean }) {
  return (
    <Link to={to} className={cn("flex items-center gap-2 select-none", className)}>
      <PracticaMark className="h-7 w-7" />
      {showWordmark ? (
        <span className="text-[15px] font-semibold tracking-tight text-foreground">
          Practica
        </span>
      ) : null}
    </Link>
  );
}

export default Logo;
