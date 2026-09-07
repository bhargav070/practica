import { Outlet } from "react-router-dom";
import Navbar from "./Navbar";

export default function AppShell() {
  return (
    <div className="min-h-screen bg-background">
      <Navbar />
      <main className="mx-auto max-w-[1400px] px-4 py-6 md:px-6 md:py-8 animate-fade-in">
        <Outlet />
      </main>
    </div>
  );
}
