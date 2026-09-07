# Practica frontend

Vite 5 + React 18 + TypeScript SPA (React Router, TanStack Query, Tailwind / shadcn).

This folder was originally a Vite/shadcn scaffold; the app routes and API wiring live under `src/`.

## Setup

```bash
copy .env.example .env
npm install
npm run dev
```

- Dev server: `http://localhost:8080`
- API base URL: `VITE_API_URL` (default in `.env.example` is `http://localhost:8000/api/v1`)

The FastAPI backend is not started by Vite. Run Docker Compose or Uvicorn from `backend/` as described in the root README.

## Scripts

| Command | Description |
| ------- | ----------- |
| `npm run dev` | Vite dev server (port 8080) |
| `npm run build` | Production bundle to `dist/` |
| `npm run preview` | Serve the production build |
| `npm run lint` | ESLint |
| `npm test` | Vitest (currently a placeholder example) |
