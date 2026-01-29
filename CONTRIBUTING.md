# Contributing

## Development setup

### Docker (recommended)

```bash
docker compose up --build
```

### Running services directly

- Backend: `uvicorn app.main:app --reload`
- Frontend: `npm run dev`

## Code style

- Backend: keep FastAPI routers thin; put business logic in `app/services/`
- Frontend: use Zustand for shared state; keep API calls in `src/services/`

## Pull requests

- Keep PRs focused (one feature/fix)
- Ensure tests pass
- Update docs when endpoints or env vars change
