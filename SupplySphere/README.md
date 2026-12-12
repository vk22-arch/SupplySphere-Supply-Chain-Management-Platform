# SupplySphere
Procurement, Warehouse, Production Planning & Quality Management Platform.

A modular educational implementation with a Next.js/TypeScript dashboard, Express REST API, PostgreSQL/Prisma data layer, FastAPI planning and analytics service, Redis, Docker Compose, API documentation, tests and CI.

## Quick start (Docker)
1. Install Docker Desktop and start it.
2. Copy `.env.example` to `.env` (defaults are for local development).
3. Run `docker compose up --build`.
4. Open:
   - Web: http://localhost:3000
   - Express API: http://localhost:4000/api/v1
   - Swagger: http://localhost:4000/docs
   - Planning/analytics: http://localhost:8000/docs
5. Demo login: `admin@supplysphere.local` / `SupplySphere123!`

Stop with `docker compose down`. To remove local demo database data too: `docker compose down -v`.

## Local development
Requirements: Node.js 20+, npm, Python 3.11+, PostgreSQL 16+, Redis 7+.
- API: `cd apps/api && npm install && npx prisma generate && npx prisma migrate dev --name init && npm run seed && npm run dev`
- Web: `cd apps/web && npm install && npm run dev`
- Python: `cd services/planning && python -m venv .venv`; activate it; `pip install -r requirements.txt`; `uvicorn app.main:app --reload --port 8000`
Set `DATABASE_URL`, `JWT_SECRET`, `REDIS_URL`, `NEXT_PUBLIC_API_URL`, and `PLANNING_SERVICE_URL` as appropriate.

## Main capabilities
- Supplier directory and supplier performance.
- Purchase orders, approval, goods receipt and duplicate receipt protection.
- Warehouses, items, stock balances, immutable inventory ledger and stock adjustments.
- Bills of materials, work orders, reservations and material issue/consumption.
- Production batches, quality inspections, holds/releases and dispatch.
- Python MRP calculation, reorder suggestions, shortage report, yield and fulfillment analytics.
- Role-based access control, audit events, health endpoints, pagination, validation and request IDs.

## API
All business routes are under `/api/v1`. See `docs/API.md`, OpenAPI at `/docs`, and `postman/SupplySphere.postman_collection.json`.
Key routes: `/auth/login`, `/dashboard`, `/suppliers`, `/purchase-orders`, `/goods-receipts`, `/inventory`, `/warehouses`, `/items`, `/boms`, `/work-orders`, `/reservations`, `/batches`, `/quality-inspections`, `/dispatches`.

## Tests and quality
- API: `cd apps/api && npm test`
- Planning: `cd services/planning && pytest`
- Web: `cd apps/web && npm run lint`
- CI workflow: `.github/workflows/ci.yml`

## Architecture & design
- Next.js owns presentation and client-side navigation only.
- Express owns authoritative manufacturing transactions and business entities.
- PostgreSQL is the system of record; Prisma schema/migrations define relational constraints.
- FastAPI owns stateless MRP and analytical calculations; it receives validated snapshots and does not duplicate authoritative records.
- Redis is provisioned for cache/job infrastructure; external integrations are safe sandbox adapters.
- Stock changes and ledger entries are committed in a database transaction. Reservation uses conditional stock updates to avoid over-allocation. Receipt idempotency uses a unique external reference.
- JWT authentication and role checks are enforced by Express. Demo seed credentials are for local use only.

## Important scope notes
This is a runnable educational reference implementation, not a certified production deployment. Supplier/shipping integrations are sandbox/mock adapters; barcode scanning is browser-assisted/manual input; no real EDI partner or carrier credentials are included. Configure HTTPS, secrets, backups, monitoring, migrations and least-privilege production roles before deployment. GitHub commit history and live deployment evidence must be created in the learner's own repository/environment.
