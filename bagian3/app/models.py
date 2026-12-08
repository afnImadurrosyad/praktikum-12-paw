from sqlalchemy import CheckConstraint, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base

# Bagian 3: model Matkul sama seperti Bagian 2, ditambah kolom
# deskripsi (soal 3.2; kolom ini dibuat lewat migrasi Alembic).
class Matkul(Base):
    __tablename__ = "matkul"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    kode: Mapped[str] = mapped_column(String(12), unique=True, nullable=False)
    nama: Mapped[str] = mapped_column(String, nullable=False)
    sks: Mapped[int] = mapped_column(Integer, nullable=False)
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)

    __table_args__ = (CheckConstraint("sks BETWEEN 1 AND 6", name="sks_1_sampai_6"),)
