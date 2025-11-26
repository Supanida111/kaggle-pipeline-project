import pandas as pd
from sqlalchemy import create_engine

DB_URI = "postgresql://admin:admin123@localhost:5432/kaggle_db"

def transform():
    print("🔧 Transforming data for Online Retail dataset...")

    engine = create_engine(DB_URI)

    # อ่านข้อมูลจาก schema raw_data
    df = pd.read_sql("SELECT * FROM raw_data.kaggle_raw", engine)

    # -------------------------------
    # 🧹 Cleaning Data
    # -------------------------------
    df.drop_duplicates(inplace=True)

    # แปลงวันที่
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")

    # ลบ Negative quantity (คืนสินค้า)
    df = df[df["Quantity"] > 0]

    # ลบ UnitPrice ที่เป็น 0 หรือ negative
    df = df[df["UnitPrice"] > 0]

    # จัดการ Missing CustomerID
    df["CustomerID"] = df["CustomerID"].fillna(0).astype(int)

    # -------------------------------
    # ✨ Feature Engineering
    # -------------------------------

    # คอลัมน์ยอดขายรวม
    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

    # แยกวันที่
    df["InvoiceDateOnly"] = df["InvoiceDate"].dt.date
    df["Year"] = df["InvoiceDate"].dt.year
    df["Month"] = df["InvoiceDate"].dt.month
    df["Hour"] = df["InvoiceDate"].dt.hour

    # -------------------------------
    # ✔ Save to production schema
    # -------------------------------
    df.to_sql(
        "kaggle_clean",
        engine,
        schema="production",
        if_exists="replace",
        index=False
    )

    print("✅ Transform Completed.")

if __name__ == "__main__":
    transform()
