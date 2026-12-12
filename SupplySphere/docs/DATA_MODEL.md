# Data model overview
```mermaid
erDiagram
  SUPPLIER ||--o{ PURCHASE_ORDER : receives
  PURCHASE_ORDER ||--|{ PURCHASE_ORDER_LINE : contains
  PURCHASE_ORDER ||--o{ GOODS_RECEIPT : fulfilled_by
  WAREHOUSE ||--o{ BIN : contains
  BIN ||--o{ STOCK_BALANCE : stores
  ITEM ||--o{ STOCK_BALANCE : balanced_as
  ITEM ||--o{ INVENTORY_LEDGER : movements
  BOM ||--|{ BOM_LINE : defines
  ITEM ||--o{ BOM_LINE : component
  BOM ||--o{ WORK_ORDER : planned_for
  WORK_ORDER ||--o{ RESERVATION : reserves
  WORK_ORDER ||--o{ PRODUCTION_BATCH : produces
  PRODUCTION_BATCH ||--o{ QUALITY_INSPECTION : inspected
```
`StockBalance` has a unique `(itemId, binId)` constraint. `GoodsReceipt.reference`, supplier code, item SKU, warehouse code, BOM code, work order number and batch code are unique. The immutable `InventoryLedger` records stock movements.
