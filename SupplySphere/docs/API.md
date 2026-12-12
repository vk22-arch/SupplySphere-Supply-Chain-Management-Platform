# API Reference
Base URL: `http://localhost:4000/api/v1`. All routes except `/auth/login` require `Authorization: Bearer <JWT>`.
Errors use `{ "error": "..." }`; validation errors may include `details`. Lists are paginated where noted. The API emits `x-request-id`.

| Method | Route | Purpose | Role |
|---|---|---|---|
| POST | `/auth/login` | Issue an 8-hour JWT | Public |
| GET | `/me` | Current principal | Any authenticated |
| GET | `/dashboard` | KPI summary | Any authenticated |
| GET/POST | `/suppliers` | Supplier directory/create | Read / Procurement |
| GET | `/warehouses` | Warehouses and bins | Any authenticated |
| GET | `/items` | Item master and balances | Any authenticated |
| GET | `/inventory` | Stock balances | Any authenticated |
| POST | `/inventory/adjust` | Audited stock adjustment | Warehouse, Finance |
| GET/POST | `/purchase-orders` | Purchase order list/create | Read / Procurement |
| PATCH | `/purchase-orders/{id}/approve` | Approve PO | Procurement, Finance |
| POST | `/goods-receipts` | Receive against approved PO (unique reference) | Warehouse, Procurement |
| GET | `/boms` | BOM versions and components | Any authenticated |
| GET/POST | `/work-orders` | Work order list/create | Read / Planner |
| POST | `/work-orders/{id}/reserve` | Reserve BOM materials atomically | Planner, Warehouse |
| POST | `/work-orders/{id}/start` | Start released work order | Planner |\n| POST | `/work-orders/{id}/issue` | Consume reserved materials and post ledger issues | Planner, Warehouse |
| GET/POST | `/batches` | Production batches | Read / Planner |
| GET/POST | `/quality-inspections` | Inspection results | Read / Quality |
| GET/POST | `/dispatches` | Dispatch records | Read / Warehouse, Finance |
| GET | `/audit` | Audit event history | Admin, Finance |

### Example requests
Login:
```json
{"email":"admin@supplysphere.local","password":"SupplySphere123!"}
```
Create receipt:
```json
{"reference":"GRN-1001","purchaseOrderId":"<approved-po-id>","lines":[{"itemId":"<item-id>","binId":"<bin-id>","quantity":10}]}
```
Reserve:
`POST /work-orders/{id}/reserve` with an empty body. The reservation transaction rolls back completely if any BOM component is short.

## Planning service
FastAPI base URL `http://localhost:8000`; interactive docs at `/docs`.
- `POST /mrp/calculate`: gross/net material requirement and reorder suggestions.
- `POST /analytics/supplier-performance`
- `POST /analytics/production-yield`
- `POST /analytics/fulfillment`
