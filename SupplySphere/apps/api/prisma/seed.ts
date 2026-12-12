import { PrismaClient } from "@prisma/client";
import bcrypt from "bcryptjs";
const p = new PrismaClient();
async function main(){
 const hash=await bcrypt.hash("SupplySphere123!",10);
 await p.user.upsert({where:{email:"admin@supplysphere.local"},update:{},create:{name:"System Administrator",email:"admin@supplysphere.local",passwordHash:hash,role:"ADMIN"}});
 const s=await p.supplier.upsert({where:{code:"SUP-001"},update:{},create:{code:"SUP-001",name:"Apex Components",contactName:"Ravi Kumar",email:"sales@apex.example",leadTimeDays:5,rating:4.8}});
 const wh=await p.warehouse.upsert({where:{code:"WH-MAIN"},update:{},create:{code:"WH-MAIN",name:"Main Warehouse",location:"Plant 01"}});
 const bin=await p.bin.upsert({where:{warehouseId_code:{warehouseId:wh.id,code:"A-01"}},update:{},create:{warehouseId:wh.id,code:"A-01"}});
 const steel=await p.item.upsert({where:{sku:"RM-STEEL-01"},update:{},create:{sku:"RM-STEEL-01",name:"Cold Rolled Steel",unit:"kg",reorderPoint:200}});
 const motor=await p.item.upsert({where:{sku:"RM-MOTOR-02"},update:{},create:{sku:"RM-MOTOR-02",name:"Drive Motor",unit:"pcs",reorderPoint:20}});
 await p.stockBalance.upsert({where:{itemId_binId:{itemId:steel.id,binId:bin.id}},update:{},create:{itemId:steel.id,binId:bin.id,quantity:840}});
 await p.stockBalance.upsert({where:{itemId_binId:{itemId:motor.id,binId:bin.id}},update:{},create:{itemId:motor.id,binId:bin.id,quantity:48}});
 const bom=await p.bom.upsert({where:{code:"BOM-PUMP-01"},update:{},create:{code:"BOM-PUMP-01",productName:"Industrial Pump",lines:{create:[{itemId:steel.id,quantity:12},{itemId:motor.id,quantity:1}]}}});
 await p.workOrder.upsert({where:{number:"WO-2026-001"},update:{},create:{number:"WO-2026-001",bomId:bom.id,plannedQuantity:30,status:"IN_PROGRESS",dueAt:new Date(Date.now()+5*86400000)}});
 console.log("Seed complete");
}
main().finally(()=>p.$disconnect());
