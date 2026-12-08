"""Bagian 2 (soal 2.2 dan 2.3): mencetak mata kuliah ber-SKS 3 urut nama,
lalu menambah satu mata kuliah (Kecerdasan Buatan, IF25-22021, 3 SKS)
bila kodenya belum ada.

Jalankan dari folder bagian2:  python coba.py
"""

from sqlalchemy import select

from app.database import Session, engine
from app.models import Matkul


def main():
    with Session(engine) as db:
        print("Mata kuliah SKS 3 (urut nama):")
        stmt = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
        for m in db.scalars(stmt):
            print(f"- {m.kode} | {m.nama} | {m.sks} SKS")

        # Soal 2.3: tambah satu mata kuliah; bila sudah ada, jangan tambah lagi.
        sudah_ada = db.scalar(select(Matkul).where(Matkul.kode == "IF25-22021"))
        if sudah_ada is None:
            db.add(Matkul(kode="IF25-22021", nama="Kecerdasan Buatan", sks=3))
            db.commit()
            print("Ditambahkan: IF25-22021 Kecerdasan Buatan (3 SKS).")
        else:
            print("IF25-22021 sudah ada, tidak ditambah lagi.")

        jumlah = len(db.scalars(select(Matkul).where(Matkul.kode == "IF25-22021")).all())
        print(f"Jumlah baris IF25-22021 di basis data: {jumlah}")


if __name__ == "__main__":
    main()
