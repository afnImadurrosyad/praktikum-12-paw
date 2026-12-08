from sqlalchemy import CheckConstraint, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base

# Bagian 2 (soal 2.1): class Matkul untuk tabel matkul
# (kolom id, kode, nama, sks; sks 1 sampai 6 seperti di schema.sql).
class Matkul(Base):
    __tablename__ = "matkul"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    kode: Mapped[str] = mapped_column(String(12), unique=True, nullable=False)
    nama: Mapped[str] = mapped_column(String, nullable=False)
    sks: Mapped[int] = mapped_column(Integer, nullable=False)

    __table_args__ = (CheckConstraint("sks BETWEEN 1 AND 6", name="sks_1_sampai_6"),)
