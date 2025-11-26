import pandas as pd
from sqlalchemy import create_engine

DB_URI = "postgresql://admin:admin123@localhost:5432/kaggle_db"

def ingest():
    print("📥 Ingesting raw CSV into PostgreSQL...")

    # โหลดไฟล์ CSV
    df = pd.read_csv("Dataset.csv")

    # สร้าง engine
    engine = create_engine(DB_URI)

    # โหลดข้อมูลเข้า schema raw_data
    df.to_sql(
        "kaggle_raw",
        engine,
        schema="raw_data",
        if_exists="replace",
        index=False
    )

    print("✅ Ingest Completed.")

if __name__ == "__main__":
    ingest()
