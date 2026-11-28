import os

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker

# =====================================================
# CONFIGURACION
# =====================================================

DB_SERVER = os.getenv("DB_SERVER")
DB_DATABASE = os.getenv("DB_DATABASE")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

FRONTEND_URL = os.getenv(
    "FRONTEND_URL",
    "http://localhost:4200"
)

connection_string = (
    f"mssql+pyodbc://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_SERVER}:1433/{DB_DATABASE}"
    "?driver=ODBC+Driver+18+for+SQL+Server"
    "&Encrypt=yes"
    "&TrustServerCertificate=no"
)

engine = create_engine(connection_string)

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)

Base = declarative_base()

# =====================================================
# MODELO
# =====================================================

class Musical(Base):
    __tablename__ = "Musicals"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    seen = Column(Boolean, default=False)

# crea la tabla si no existe
Base.metadata.create_all(bind=engine)

# =====================================================
# FASTAPI
# =====================================================

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =====================================================
# DTO
# =====================================================

class MusicalCreate(BaseModel):
    title: str

# =====================================================
# ENDPOINTS
# =====================================================

@app.get("/musicals")
def get_musicals():

    db = SessionLocal()

    try:
        musicals = db.query(Musical).all()

        return [
            {
                "id": m.id,
                "title": m.title,
                "seen": m.seen
            }
            for m in musicals
        ]

    finally:
        db.close()


@app.post("/musicals")
def create_musical(musical: MusicalCreate):

    db = SessionLocal()

    try:
        new_musical = Musical(
            title=musical.title,
            seen=False
        )

        db.add(new_musical)
        db.commit()
        db.refresh(new_musical)

        return {
            "id": new_musical.id,
            "title": new_musical.title,
            "seen": new_musical.seen
        }

    finally:
        db.close()


@app.put("/musicals/{musical_id}/seen")
def mark_as_seen(musical_id: int):

    db = SessionLocal()

    try:

        musical = (
            db.query(Musical)
            .filter(Musical.id == musical_id)
            .first()
        )

        if not musical:
            raise HTTPException(
                status_code=404,
                detail="Musical not found"
            )

        musical.seen = True

        db.commit()
        db.refresh(musical)

        return {
            "id": musical.id,
            "title": musical.title,
            "seen": musical.seen
        }

    finally:
        db.close()


@app.delete("/musicals/{musical_id}")
def delete_musical(musical_id: int):

    db = SessionLocal()

    try:

        musical = (
            db.query(Musical)
            .filter(Musical.id == musical_id)
            .first()
        )

        if not musical:
            raise HTTPException(
                status_code=404,
                detail="Musical not found"
            )

        db.delete(musical)
        db.commit()

        return {
            "message": "Deleted"
        }

    finally:
        db.close()