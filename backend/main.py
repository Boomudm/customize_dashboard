from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import SessionLocal, CheckweigherData, engine
import datetime

# สร้างตารางข้อมูลหากยังไม่มี (ถ้ามีแล้วมันจะข้ามไป)
# ในการใช้งานจริง ควรย้ายส่วนนี้ไปจัดการผ่าน Alembic (Migration Tool)
from database import Base
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Checkweigher IoT Dashboard API")

# 1. ตั้งค่า CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Dependency สำหรับจัดการ Database Session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 3. API Endpoints

# ดึงข้อมูลล่าสุด (สำหรับ Real-time Chart)
@app.get("/api/logs")
def get_logs(limit: int = 150, db: Session = Depends(get_db)):
    logs = db.query(CheckweigherData)\
             .order_by(CheckweigherData.timestamp.desc())\
             .limit(limit)\
             .all()
    
    # แปลงเป็น JSON (เรียงจากเก่าไปใหม่เพื่อให้ Chart วาดทับต่อเนื่องได้)
    return [
        {
            "id": log.id,
            "timestamp": log.timestamp.isoformat(),
            "sku": log.sku,
            "weight": log.weight,
            "status": log.status
        } for log in reversed(logs)
    ]

# ดึงสถิติสรุป (สำหรับ Pie Chart: PASS/OVER/UNDER)
@app.get("/api/summary")
def get_summary(db: Session = Depends(get_db)):
    total = db.query(CheckweigherData).count()
    
    # ป้องกันกรณี total เป็น 0 เพื่อไม่ให้เกิด ZeroDivisionError
    if total == 0:
        return {"pass_pct": 0, "under_pct": 0, "over_pct": 0}
        
    pass_count = db.query(CheckweigherData).filter(CheckweigherData.status == 'PASS').count()
    under_count = db.query(CheckweigherData).filter(CheckweigherData.status == 'UNDER').count()
    over_count = db.query(CheckweigherData).filter(CheckweigherData.status == 'OVER').count()
    
    return {
        "pass_pct": round((pass_count / total) * 100, 1),
        "under_pct": round((under_count / total) * 100, 1),
        "over_pct": round((over_count / total) * 100, 1)
    }
# Endpoint ทดสอบ
@app.get("/")
def read_root():
    return {"message": "Checkweigher API is running!"}

@app.get("/api/current-weight")
def get_current_weight(db: Session = Depends(get_db)): # เพิ่มตรงนี้ครับ
    latest_data = db.query(CheckweigherData).order_by(CheckweigherData.id.desc()).first()
    
    if latest_data:
        return {"weight": latest_data.weight}
    return {"weight": 0}