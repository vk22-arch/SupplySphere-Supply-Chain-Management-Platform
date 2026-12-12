# Operations and incident runbook
- **Stock mismatch:** compare `StockBalance` with `InventoryLedger` by item/bin; identify missing/duplicate movement references; correct through the audited adjustment endpoint, never by editing ledger history.
- **Reservation conflict:** retry only after re-reading balances; the reservation transaction is all-or-nothing. Do not blindly retry non-idempotent receipt calls.
- **Duplicate receipt:** unique receipt reference returns a conflict; reconcile the original receipt before creating a new reference.
- **Incorrect BOM:** deactivate/replace the BOM version for future work orders; do not mutate component requirements on released orders without controlled review.
- **Supplier delay:** compare expected date, supplier lead time and open PO lines; communicate revised ETA and recalculate MRP.
- **Quality hold:** keep the batch undispatched until a passed inspection is recorded.
- **Queue backlog:** inspect work-order status and service health; restart workers only after confirming retry safety.
## Deployment checklist
Use managed PostgreSQL with private networking, TLS, strong unique secrets, restricted DB roles, HTTPS reverse proxy, scheduled encrypted backups, tested restores, log retention, alerting, dependency scanning, migration approval and documented rollback. Do not expose PostgreSQL or Redis publicly.
