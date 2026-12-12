# Architecture
```mermaid
flowchart LR
  U[Operations users] --> W[Next.js App Router]
  W -->|JWT REST| E[Express business API]
  E --> P[(PostgreSQL system of record)]
  E --> R[(Redis cache / job broker)]
  E -->|Validated planning snapshot| F[FastAPI MRP & analytics]
  F -->|Calculations| E
  E --> S[Sandbox supplier / carrier adapters]
```
## Ownership
- Express + PostgreSQL: users, suppliers, warehouses, bins, item master, purchase orders, receipts, stock balances/ledger, BOMs, work orders, reservations, batches, inspections, dispatches and audit events.
- FastAPI: stateless calculations only; it does not persist business entities.
- Next.js: UI state and presentation, never authoritative stock/approval logic.
- Redis: provisioned for cache and retry-safe background work; no external job integration is enabled in this educational baseline.
