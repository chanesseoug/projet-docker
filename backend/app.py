from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os, psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB = {
    "dbname": os.getenv("POSTGRES_DB", "mydb"),
    "user": os.getenv("POSTGRES_USER", "user"),
    "password": os.getenv("POSTGRES_PASSWORD", "password"),
    "host": os.getenv("POSTGRES_HOST", "db"), 
    "port": os.getenv("POSTGRES_PORT", "5432"),
}

def connect():
    return psycopg2.connect(**DB)

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/data")
def get_data():
    with connect() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT id, name FROM test ORDER BY id;")
            rows = cur.fetchall()
    return {"data": rows}
