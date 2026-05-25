import random
from datetime import datetime, timedelta
from database import SessionLocal, CheckweigherData

def generate_mock_data():
    session = SessionLocal()
    total_records = 1_000_000
    batch_size = 10_000
    
    skus = ['SKU-A', 'SKU-B', 'SKU-C']
    target_weight = 500.0
    
    # ย้อนหลังไป 1 ล้านวินาที (ประมาณ 11.5 วัน)
    start_time = datetime.now() - timedelta(seconds=total_records)
    
    records = []
    print("Starting data generation...")
    
    for i in range(total_records):
        current_time = start_time + timedelta(seconds=i)
        sku = random.choice(skus)
        
        # จำลองค่าน้ำหนักคล้ายกับโค้ด JS ใน UI เดิม
        rand_val = random.random()
        if rand_val < 0.85:
            weight = target_weight + (random.random() - 0.5) * 8
            status = 'PASS'
        elif rand_val < 0.93:
            weight = 495.0 - random.random() * 3
            status = 'UNDER'
        else:
            weight = 505.0 + random.random() * 3
            status = 'OVER'
            
        records.append(
            CheckweigherData(
                timestamp=current_time,
                sku=sku,
                weight=round(weight, 2),
                lower_limit=495.0,
                upper_limit=505.0,
                status=status
            )
        )
        
        # Bulk insert ทุกๆ 10,000 rows
        if len(records) >= batch_size:
            session.bulk_save_objects(records)
            session.commit()
            records = []
            print(f"Inserted {i + 1} records...")

    if records:
        session.bulk_save_objects(records)
        session.commit()
        
    session.close()
    print("Successfully generated 1,000,000 rows.")

if __name__ == "__main__":
    generate_mock_data()