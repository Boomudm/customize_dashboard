from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Index
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

# เดิม: DATABASE_URL = "postgresql://user:password@localhost:5432/checkweigher_db"
# ใหม่: ใช้ SQLite แทน (มันจะสร้างไฟล์ในโฟลเดอร์ backend ให้คุณเอง)
DATABASE_URL = "sqlite:///./checkweigher.db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class CheckweigherData(Base):
    __tablename__ = "checkweigher_logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, nullable=False)
    sku = Column(String(50), nullable=False)
    weight = Column(Float, nullable=False)
    lower_limit = Column(Float, nullable=False)
    upper_limit = Column(Float, nullable=False)
    status = Column(String(10), nullable=False) # 'PASS', 'OVER', 'UNDER'

# สร้าง Index สำหรับ time-series query
Index('idx_timestamp_sku', CheckweigherData.timestamp, CheckweigherData.sku)

Base.metadata.create_all(bind=engine)