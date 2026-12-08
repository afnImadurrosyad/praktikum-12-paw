from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import get_db
from .models import Matkul

# Bagian 3: API P11 yang sama, tetapi datanya dibaca dari PostgreSQL
# (bukan lagi list Python). Batas bawaan GET /matkul tetap 5 + A = 10.
app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])

# Aturan validasi sama seperti P11: kode berpola IF00-00000,
# nama minimal 3 huruf, SKS 1 sampai 6.
class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)
    deskripsi: str | None = None

class MatkulOut(BaseModel):
    kode: str
    nama: str
    sks: int
    deskripsi: str | None = None

@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(sks: int | None = None, batas: int = 10, db: Session = Depends(get_db)):
    stmt = select(Matkul).order_by(Matkul.kode)
    if sks is not None:
        stmt = stmt.where(Matkul.sks == sks)
    return db.scalars(stmt).all()[:batas]

@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if matkul is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    return matkul

@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}!"}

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

# Pengayaan Bagian 3: PUT dan DELETE dengan 404 bila kode tidak ada.
@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, matkul: MatkulIn, db: Session = Depends(get_db)):
    lama = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if lama is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    lama.nama = matkul.nama
    lama.sks = matkul.sks
    lama.deskripsi = matkul.deskripsi
    db.commit()
    db.refresh(lama)
    return lama

@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str, db: Session = Depends(get_db)):
    lama = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if lama is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    db.delete(lama)
    db.commit()
    return None
