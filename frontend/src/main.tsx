import { createRoot } from "react-dom/client";
import { AuthProvider } from "@/context/auth-context";
import { ThemeProvider } from "@/components/practica/ThemeProvider";
import App from "./App.tsx";
import "./index.css";

createRoot(document.getElementById("root")!).render(
  <ThemeProvider>
    <AuthProvider>
      <App />
    </AuthProvider>
  </ThemeProvider>
);
