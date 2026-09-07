import { Link, NavLink, useLocation, useNavigate } from "react-router-dom";
import { useState } from "react";
import { Flame, ChevronDown, Settings, LogOut, User, Menu } from "lucide-react";
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuLabel,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { Sheet, SheetContent, SheetHeader, SheetTitle, SheetTrigger } from "@/components/ui/sheet";
import ThemeToggle from "@/components/practica/ThemeToggle";
import { Logo } from "@/components/practica/PracticaLogo";
import { cn } from "@/lib/utils";
import { useAuth } from "@/context/auth-context";
import { useSelectedExam } from "@/hooks/useSelectedExam";

export { Logo } from "@/components/practica/PracticaLogo";

const appLinks = [
  { to: "/app", label: "Dashboard", end: true },
  { to: "/app/gk", label: "GK" },
  { to: "/app/current-affairs", label: "Current Affairs" },
  { to: "/app/subjects", label: "Subjects" },
  { to: "/app/notes", label: "Notes" },
  { to: "/app/mock-tests", label: "Mocks" },
  { to: "/app/target-practice", label: "Mission" },
  { to: "/app/exams", label: "Exams" },
];

const marketingLinks = [
  { to: "/", label: "Home" },
  { to: "/#features", label: "Features" },
  { to: "/#exams", label: "Exams" },
  { to: "/pricing", label: "Pricing" },
];

export default function Navbar() {
  const { pathname } = useLocation();
  const nav = useNavigate();
  const [mobileOpen, setMobileOpen] = useState(false);
  const isApp = pathname.startsWith("/app");
  const { user, logout, accessToken, loading } = useAuth();
  const isLoggedIn = Boolean(accessToken);
  const showAppNav = isApp || (isLoggedIn && pathname === "/pricing");
  const { examCode } = useSelectedExam();
  const initials = (user?.full_name || user?.email || "U")
    .split(/\s+|@/)
    .filter(Boolean)
    .slice(0, 2)
    .map((s) => s[0]?.toUpperCase())
    .join("");

  const logoTo = isLoggedIn ? "/app" : "/";
  const mobileLinks = showAppNav ? appLinks : marketingLinks;

  return (
    <header className="sticky top-0 z-40 border-b border-border bg-background/85 backdrop-blur supports-[backdrop-filter]:bg-background/70">
      <div className="mx-auto flex h-14 max-w-[1400px] items-center justify-between px-4 md:px-6">
        <div className="flex items-center gap-3 md:gap-8">
          <Sheet open={mobileOpen} onOpenChange={setMobileOpen}>
              <SheetTrigger asChild>
                <button
                  type="button"
                  className="grid h-9 w-9 place-items-center rounded-md border border-border text-muted-foreground hover:bg-secondary md:hidden"
                  aria-label="Open menu"
                >
                  <Menu className="h-4 w-4" />
                </button>
              </SheetTrigger>
              <SheetContent side="left" className="w-[280px] p-0">
                <SheetHeader className="border-b border-border px-4 py-4 text-left">
                  <SheetTitle className="sr-only">Navigation</SheetTitle>
                  <Logo to={logoTo} />
                </SheetHeader>
                <nav className="flex flex-col gap-0.5 p-3">
                  {mobileLinks.map((l) => (
                    <NavLink
                      key={l.to}
                      to={l.to}
                      end={"end" in l ? Boolean(l.end) : false}
                      onClick={() => setMobileOpen(false)}
                      className={({ isActive }) =>
                        cn(
                          "rounded-md px-3 py-2.5 text-[14px] font-medium text-muted-foreground transition-colors hover:bg-secondary hover:text-foreground",
                          isActive && "bg-secondary text-foreground",
                        )
                      }
                    >
                      {l.label}
                    </NavLink>
                  ))}
                  {showAppNav ? (
                    <Link
                      to="/app/exams"
                      onClick={() => setMobileOpen(false)}
                      className="mt-2 rounded-md border border-border px-3 py-2 font-mono text-[12px] text-muted-foreground hover:bg-secondary"
                    >
                      Exam: {examCode.toUpperCase()}
                    </Link>
                  ) : null}
                </nav>
              </SheetContent>
            </Sheet>

          <Logo to={logoTo} />

          {showAppNav && (
            <nav className="hidden items-center gap-1 md:flex">
              {appLinks.map((l) => (
                <NavLink
                  key={l.to}
                  to={l.to}
                  end={l.end}
                  className={({ isActive }) =>
                    cn(
                      "rounded-md px-3 py-1.5 text-[13px] font-medium text-muted-foreground transition-colors hover:bg-secondary hover:text-foreground",
                      isActive && "bg-secondary text-foreground",
                    )
                  }
                >
                  {l.label}
                </NavLink>
              ))}
            </nav>
          )}
          {!showAppNav && (
            <nav className="hidden items-center gap-6 md:flex">
              {marketingLinks.map((l) => (
                <Link key={l.to} to={l.to} className="text-[13px] text-muted-foreground hover:text-foreground">
                  {l.label}
                </Link>
              ))}
            </nav>
          )}
        </div>

        <div className="flex items-center gap-2">
          <ThemeToggle />
          {isLoggedIn ? (
            <>
              {showAppNav ? (
                <>
                  <Link
                    to="/app/exams"
                    className="hidden rounded-md border border-border px-2 py-1 font-mono text-[11px] text-muted-foreground transition-colors hover:border-primary/40 hover:bg-primary/5 hover:text-foreground lg:inline"
                    title="Change exam"
                  >
                    {examCode.toUpperCase()}
                  </Link>
                  <div className="hidden items-center gap-1.5 rounded-md border border-border bg-secondary/60 px-2.5 py-1 sm:flex">
                    <Flame className="h-3.5 w-3.5 text-warning" />
                    <span className="font-mono text-[12px] font-semibold">{user?.streak_count ?? "—"}</span>
                  </div>
                </>
              ) : null}
              <DropdownMenu>
                <DropdownMenuTrigger className="flex items-center gap-1.5 rounded-md p-0.5 pr-2 hover:bg-secondary">
                  <Avatar className="h-7 w-7">
                    {user?.avatar_url ? <AvatarImage src={user.avatar_url} alt="" /> : null}
                    <AvatarFallback className="bg-primary/15 text-[11px] font-semibold text-primary">{initials.slice(0, 2)}</AvatarFallback>
                  </Avatar>
                  <ChevronDown className="h-3.5 w-3.5 text-muted-foreground" />
                </DropdownMenuTrigger>
                <DropdownMenuContent align="end" className="w-56">
                  <DropdownMenuLabel className="font-normal">
                    <div className="text-[13px] font-medium">{user?.full_name ?? (loading ? "Loading…" : "Account")}</div>
                    <div className="text-[11px] text-muted-foreground">{user?.email ?? ""}</div>
                  </DropdownMenuLabel>
                  <DropdownMenuSeparator />
                  <DropdownMenuItem asChild>
                    <Link to="/app">
                      <User className="mr-2 h-3.5 w-3.5" />
                      Dashboard
                    </Link>
                  </DropdownMenuItem>
                  <DropdownMenuItem asChild>
                    <Link to="/app/profile">
                      <User className="mr-2 h-3.5 w-3.5" />
                      Profile
                    </Link>
                  </DropdownMenuItem>
                  <DropdownMenuItem asChild>
                    <Link to="/pricing">
                      <Settings className="mr-2 h-3.5 w-3.5" />
                      Plans
                    </Link>
                  </DropdownMenuItem>
                  <DropdownMenuSeparator />
                  <DropdownMenuItem
                    onClick={() => {
                      logout();
                      nav("/login");
                    }}
                  >
                    <LogOut className="mr-2 h-3.5 w-3.5" />
                    Log out
                  </DropdownMenuItem>
                </DropdownMenuContent>
              </DropdownMenu>
            </>
          ) : !loading ? (
            <>
              <Link to="/login" className="rounded-md px-3 py-1.5 text-[13px] font-medium text-muted-foreground hover:text-foreground">
                Log in
              </Link>
              <Link
                to="/signup"
                className="rounded-md bg-primary px-3 py-1.5 text-[13px] font-semibold text-primary-foreground transition-colors hover:bg-primary/90"
              >
                Start practicing
              </Link>
            </>
          ) : null}
        </div>
      </div>
    </header>
  );
}
