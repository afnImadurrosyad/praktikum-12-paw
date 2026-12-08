# Praktikum 12 PAW — Basis Data PostgreSQL

- Nama: Afnan Imadurrosyad
- NIM: 124140125
- Kelas: RB
- Mata kuliah: Pengembangan Aplikasi Web (IF25-22014)
- Sesi: 62 — Basis Data PostgreSQL

## Isi

- `bagian1/query.sql` — Query SQL: tambah mahasiswa dan KRS, KRS lengkap
  semester 3 (JOIN tiga tabel), total SKS per mahasiswa di atas 6
  (GROUP BY dan HAVING). Basis data `krs_124140125`.
- `bagian2/` — SQLAlchemy: `database.py` (fungsi `get_db`), model `Matkul`,
  `coba.py`, dan API FastAPI (`app/main.py`) yang membaca dari PostgreSQL.
  Basis data `krs_124140125`.
- `bagian3/` — Alembic (migrasi pertama tabel matkul, migrasi tambah kolom
  `deskripsi`) dan API P11 yang datanya dipindah ke PostgreSQL
  (GET, POST, PUT, DELETE). Basis data `p12_bagian3`.
- `bagian4/` — Studi kasus web UTS (Koleksi wisata Lampung): tabel `kategori`
  dan `item`, API FastAPI dengan migrasi Alembic (GET, POST, PUT, DELETE
  item), halaman web yang memakai fetch ke API, dan
  `124140125_TUGAS3_PEMWEB.pdf`. Basis data `wisata_124140125`.

## Cara menjalankan

1. Pasang PostgreSQL 16 dan buat basis data `krs_124140125`, `p12_bagian3`,
   dan `wisata_124140125`.
2. Di tiap folder bagian, salin `.env.example` menjadi `.env` lalu isi
   `DATABASE_URL` (berkas `.env` tidak ikut di-commit).
3. Buat virtualenv dan pasang pustaka: `pip install -r requirements.txt`.
4. Bagian 1: `psql -d krs_124140125 -f bagian2/schema.sql`, lalu
   `-f bagian2/seed.sql`, lalu `-f bagian1/query.sql`.
5. Bagian 2: dari folder `bagian2`, jalankan `python coba.py`, lalu
   `uvicorn app.main:app --port 8000`.
6. Bagian 3: dari folder `bagian3`, jalankan `alembic upgrade head`, lalu
   `uvicorn app.main:app --port 8000`.
7. Bagian 4: dari folder `bagian4`, jalankan `alembic upgrade head`,
   `python -m api.seed_wisata`, lalu `uvicorn api.main:app --port 8001`.
   Halaman web memakai kode UTS asli di `web-uts/` (React + Vite):
   dari folder `web-uts`, jalankan `npm install` lalu
   `npm run dev -- --port 3001`, dan buka `http://localhost:3001/koleksi`.

Bukti pengujian ada di `BUKTI-UJI.md`.
