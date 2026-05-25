from sqlalchemy import Column, Integer, String, Float, DateTime, Index
# สมมติว่าคุณสร้าง Base = declarative_base() ไว้ในไฟล์ database.py
from database import Base 

class CheckweigherData(Base):
    __tablename__ = "checkweigher_logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, nullable=False)
    sku = Column(String(50), nullable=False)
    weight = Column(Float, nullable=False)
    lower_limit = Column(Float, nullable=False)
    upper_limit = Column(Float, nullable=False)
    status = Column(String(10), nullable=False) # 'PASS', 'OVER', 'UNDER'

# สร้าง Composite Index เพื่อให้ค้นหาตามเวลาและ SKU ได้เร็วขึ้น (สำคัญมากสำหรับข้อมูล 1M rows)
Index('idx_timestamp_sku', CheckweigherData.timestamp, CheckweigherData.sku)