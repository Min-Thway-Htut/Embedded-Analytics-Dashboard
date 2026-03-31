from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2
from datetime import date
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

POSTGRES_HOST = os.getenv("POSTGRES_HOST", "pg")
POSTGRES_DB = os.getenv("POSTGRES_DB", "salesdb")
POSTGRES_USER = os.getenv("POSTGRES_USER", "admin")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "admin")
POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", 5432))

app = FastAPI()

# DB connection
conn = psycopg2.connect(
    host=POSTGRES_HOST,
    database=POSTGRES_DB,
    user=POSTGRES_USER,
    password=POSTGRES_PASSWORD,
    port=POSTGRES_PORT
)
cur = conn.cursor()

class Sale(BaseModel):
    sale_date: date
    amount: int

@app.post("/sales")
def add_sale(sale: Sale):
    cur.execute(
        "INSERT INTO sales (sale_date, amount) VALUES (%s, %s)",
        (sale.sale_date, sale.amount)
    )
    conn.commit()
    return {"message": "Sale added"}

@app.get("/sales")
def get_sales():
    cur.execute("SELECT * FROM sales ORDER BY sale_date")
    rows = cur.fetchall()
    return [{"id": r[0], "sale_date": str(r[1]), "amount": r[2]} for r in rows]