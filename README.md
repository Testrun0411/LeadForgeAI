# LeadForgeAI

LeadForgeAI is a platform for discovering and organizing publicly available business contact information. It is designed to respect site terms, robots directives, applicable law, and rate limits; it must not be used to bypass access controls or collect private data.

## Sprint 1 foundation

- **API:** FastAPI service with typed settings and `GET /api/v1/health`.
- **Web:** Next.js application with a minimal landing page.
- **Infrastructure:** Docker Compose for the API, web app, and PostgreSQL 16.
- **Quality:** API test and web typecheck/build GitHub Actions workflow.

## Local development

1. Copy `.env.example` to `.env` and replace the example database password.
2. Start the stack with `docker compose up --build`.
3. Visit `http://localhost:3000` and `http://localhost:8000/api/v1/health`.

### Run the API tests

```bash
cd backend
python -m pip install ".[dev]"
pytest
```

### Run the web app

```bash
cd frontend
npm install
npm run dev
```

## Structure

```text
backend/               FastAPI application and tests
frontend/              Next.js application
docker-compose.yml     Local API, web, and PostgreSQL stack
```

## Next milestone

The next sprint will add data models and a compliant crawl-job workflow before any extraction or enrichment features.
