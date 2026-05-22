from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sqlite3
from typing import Optional

app = FastAPI(title="Warsaw Beauty Salon Explorer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SalonUpdate(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    district: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None
    services: Optional[str] = None
    price_range: Optional[str] = None
    rating: Optional[float] = None

def get_db_connection():
    conn = sqlite3.connect('salons.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/api/salons")
def get_salons():
    conn = get_db_connection()
    salons = conn.execute('SELECT id, name, district, rating, price_range, services FROM salons').fetchall()
    conn.close()
    return [dict(salon) for salon in salons]

@app.get("/api/salons/{salon_id}")
def get_salon(salon_id: int):
    conn = get_db_connection()
    salon = conn.execute('SELECT * FROM salons WHERE id = ?', (salon_id,)).fetchone()
    conn.close()

    if salon is None:
        raise HTTPException(status_code=404, detail="Salon nie został znaleziony")
    return dict(salon)

@app.put("/api/salons/{salon_id}")
def update_salon(salon_id: int, salon_update: SalonUpdate):
    conn = get_db_connection()
    salon = conn.execute('SELECT * FROM salons WHERE id = ?', (salon_id,)).fetchone()

    if salon is None:
        conn.close()
        raise HTTPException(status_code=404, detail="Salon nie został znaleziony")

    update_data = salon_update.dict(exclude_unset=True)
    if not update_data:
        conn.close()
        return {"message": "Brak danych do aktualizacji"}

    query_parts = []
    values = []
    for key, value in update_data.items():
        query_parts.append(f"{key} = ?")
        values.append(value)

    values.append(salon_id)
    query = f"UPDATE salons SET {', '.join(query_parts)} WHERE id = ?"

    conn.execute(query, values)
    conn.commit()
    conn.close()

    return {"message": "Dane salonu zostały pomyślnie zaktualizowane"}