from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_mrp_shortage():
 r=client.post("/mrp/calculate",json={"demand":10,"materials":[{"sku":"S1","on_hand":20,"reserved":5}],"bom":[{"sku":"S1","quantity_per_unit":3}]})
 assert r.status_code==200 and r.json()["materials"][0]["net_shortage"]==15
def test_invalid_demand():
 r=client.post("/mrp/calculate",json={"demand":0,"materials":[],"bom":[]})
 assert r.status_code==422
def test_yield():
 assert client.post("/analytics/production-yield",json={"produced":90,"rejected":10}).json()["yield_percent"]==90
