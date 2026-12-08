from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import get_db
from .models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])

# Aturan validasi sama seperti P11: kode berpola IF00-00000,
# nama minimal 3 huruf, SKS 1 sampai 6.
class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)

class MatkulOut(BaseModel):
    kode: str
    nama: str
    sks: int

@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

# Bagian 2: GET /matkul dan POST /matkul memakai basis data
# (409 bila kode sudah ada).
@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(db: Session = Depends(get_db)):
    return db.scalars(select(Matkul).order_by(Matkul.kode)).all()

@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(matkul: MatkulIn, db: Session = Depends(get_db)):
    sudah_ada = db.scalar(select(Matkul).where(Matkul.kode == matkul.kode))
    if sudah_ada is not None:
        raise HTTPException(status_code=409, detail="Kode sudah ada")
    baru = Matkul(**matkul.model_dump())
    db.add(baru)
    db.commit()
    db.refresh(baru)
    return baru
