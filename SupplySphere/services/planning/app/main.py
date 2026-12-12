from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
app=FastAPI(title="SupplySphere Planning & Analytics",version="1.0.0")
class Material(BaseModel):
    sku:str
    on_hand:float=Field(ge=0)
    reserved:float=Field(default=0,ge=0)
    reorder_point:float=Field(default=0,ge=0)
    safety_stock:float=Field(default=0,ge=0)
    lead_time_days:int=Field(default=7,ge=0)
class Requirement(BaseModel):
    sku:str
    quantity_per_unit:float=Field(gt=0)
class MRPRequest(BaseModel):
    demand:float=Field(gt=0)
    materials:List[Material]
    bom:List[Requirement]
@app.get("/health")
def health(): return {"status":"ok","service":"planning"}
@app.post("/mrp/calculate")
def calculate(payload:MRPRequest):
    available={m.sku:m.on_hand-m.reserved for m in payload.materials}
    rows=[]
    for req in payload.bom:
        m=next((x for x in payload.materials if x.sku==req.sku),None)
        if not m: raise HTTPException(422,f"Missing material master for {req.sku}")
        gross=req.quantity_per_unit*payload.demand
        net=max(0,gross-available[req.sku])
        target=max(m.reorder_point,m.safety_stock)
        rows.append({"sku":req.sku,"gross_requirement":round(gross,3),"available":round(available[req.sku],3),"net_shortage":round(net,3),"reorder_suggestion":round(max(net,target-available[req.sku],0),3),"lead_time_days":m.lead_time_days})
    return {"demand":payload.demand,"materials":rows,"shortage_count":sum(x["net_shortage"]>0 for x in rows),"assumptions":["On-hand less reserved is available stock.","No scheduled receipts or scrap factor included.","BOM usage is linear with demand."]}
class SupplierMetric(BaseModel):
    supplier:str
    on_time_deliveries:int=Field(ge=0)
    total_deliveries:int=Field(gt=0)
    accepted_units:int=Field(ge=0)
    received_units:int=Field(gt=0)
@app.post("/analytics/supplier-performance")
def supplier_performance(rows:List[SupplierMetric]):
    return [{"supplier":r.supplier,"on_time_rate":round(100*r.on_time_deliveries/r.total_deliveries,2),"acceptance_rate":round(100*r.accepted_units/r.received_units,2)} for r in rows]
class YieldInput(BaseModel):
    produced:float=Field(ge=0)
    rejected:float=Field(ge=0)
@app.post("/analytics/production-yield")
def yield_report(x:YieldInput):
    total=x.produced+x.rejected
    return {"good_units":x.produced,"rejected_units":x.rejected,"yield_percent":round(100*x.produced/total,2) if total else 0}
class Fulfillment(BaseModel):
    dispatched:float=Field(ge=0)
    ordered:float=Field(gt=0)
@app.post("/analytics/fulfillment")
def fulfillment(x:Fulfillment):
    return {"fulfillment_percent":round(100*min(x.dispatched,x.ordered)/x.ordered,2),"remaining":max(0,x.ordered-x.dispatched)}
