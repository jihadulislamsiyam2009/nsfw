# Web IDE (Phase 1–2 Foundation)

A production-oriented foundation for a web-based IDE (Replit/IDX style) with a **FastAPI + PostgreSQL** backend and a **React + Monaco** frontend.

## Tech Stack

- **Frontend:** React 18, TypeScript, Vite, TailwindCSS, Zustand, Monaco Editor, WebSocket
- **Backend:** Python 3.11+, FastAPI, SQLAlchemy, PostgreSQL, Redis
- **Dev Infra:** Docker Compose

## Features implemented (Phase 1–2)

- User registration + login (JWT access + refresh tokens)
- Project CRUD
- File CRUD (persisted in DB)
- Monaco editor with syntax highlighting
- File tree navigation
- WebSocket broadcast for file events (create/update/delete)

> Execution and AI integrations are scaffolded and will be implemented in later phases.

## Local Development (Docker Compose)

### 1) Prerequisites

- Docker + Docker Compose

### 2) Start the stack

```bash
docker compose up --build
```

Services:

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/api
- Backend docs (Swagger): http://localhost:8000/docs

### 3) Environment configuration

Copy examples if you want to run outside Docker:

- `backend/.env.example` → `backend/.env`
- `frontend/.env.example` → `frontend/.env`

## API Overview

### Auth

- `POST /api/auth/register`
- `POST /api/auth/login`
- `POST /api/auth/refresh`
- `POST /api/auth/logout`
- `GET /api/auth/me`

### Projects

- `GET /api/projects`
- `POST /api/projects`
- `GET /api/projects/{id}`
- `PUT /api/projects/{id}`
- `DELETE /api/projects/{id}`

### Files

- `GET /api/projects/{project_id}/files`
- `GET /api/files/{id}`
- `POST /api/projects/{project_id}/files`
- `PUT /api/files/{id}`
- `DELETE /api/files/{id}`
- `POST /api/files/{id}/rename`
- `POST /api/files/{id}/move`

### WebSocket

- `GET /ws?token=<accessToken>&projectId=<projectId>`

The backend broadcasts events like:

- `file_created`, `file_updated`, `file_deleted`

## Repository Structure

- `frontend/` React app
- `backend/` FastAPI app

## Notes

- For local development convenience, the backend auto-creates DB tables on startup. For production, use Alembic (`backend/migrations/`).
