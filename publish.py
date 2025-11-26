import pandas as pd
from sqlalchemy import create_engine
import gspread
from gspread_dataframe import set_with_dataframe
from oauth2client.service_account import ServiceAccountCredentials

DB_URI = "postgresql://admin:admin123@localhost:5432/kaggle_db"

def publish():
    print("🚀 Publishing to Google Sheets...")

    # โหลดข้อมูลจาก production schema
    engine = create_engine(DB_URI)
    df = pd.read_sql("SELECT * FROM production.kaggle_clean", engine)

    # -------------------------
    # เชื่อมต่อ Google Sheets
    scope = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

    creds = ServiceAccountCredentials.from_json_keyfile_name(
        "credentials.json", scope
    )
    client = gspread.authorize(creds)

    # เปิดไฟล์ Google Sheets (ต้องสร้างเองก่อน)
    spreadsheet = client.open("Kaggle Dashboard")
    sheet = spreadsheet.worksheet("Data")

    # ล้างข้อมูลเดิม
    sheet.clear()

    # เขียน DataFrame ลงไป
    set_with_dataframe(sheet, df)

    print("✅ Publish Completed.")

if __name__ == "__main__":
    publish()
