# Bukti Uji — Praktikum 12 PAW (Basis Data PostgreSQL)

Pengujian dilakukan di VM ini pada 8 Des 2026 (PostgreSQL 16.16, Python 3.12,
SQLAlchemy 2.1.10). NIM: 124140125 — A = 5, B = 2.

## Bagian 1: Basis Data di Aplikasi Web dan PostgreSQL

PostgreSQL 16 dipasang dengan `apt-get install postgresql`; cluster 16/main
online di port 5432. Pengguna `p12` dibuat, beserta tiga basis data:
`krs_124140125`, `p12_bagian3`, `wisata_124140125`.

```sql
-- schema.sql di krs_124140125
CREATE TABLE  -- mahasiswa, matkul, krs
-- seed.sql
INSERT 0 3    -- mahasiswa: Rani, Bima, Sari
INSERT 0 5    -- matkul: IF25-22014, IF25-22017, IF25-21012, IF25-21020, IF25-21099
INSERT 0 6    -- krs
```

`query.sql` dijalankan dengan `psql -d krs_124140125 -f query.sql`:

```
INSERT 0 1   -- mahasiswa Afnan Imadurrosyad (124140125)
INSERT 0 3   -- krs: IF25-22014, IF25-22017, IF25-21012 (semester 3)

-- KRS lengkap semester 3 (JOIN tiga tabel): 9 baris
124140125 | Afnan Imadurrosyad | IF25-21012 | Basis Data                   | 3 | 3
124140125 | Afnan Imadurrosyad | IF25-22014 | Pengembangan Aplikasi Web    | 3 | 3
124140125 | Afnan Imadurrosyad | IF25-22017 | Pengembangan Aplikasi Mobile | 3 | 3
124140102 | Bima               | IF25-21020 | Jaringan Komputer            | 3 | 3
124140102 | Bima               | IF25-22014 | Pengembangan Aplikasi Web    | 3 | 3
124140101 | Rani               | IF25-21012 | Basis Data                   | 3 | 3
124140101 | Rani               | IF25-22014 | Pengembangan Aplikasi Web    | 3 | 3
124140101 | Rani               | IF25-22017 | Pengembangan Aplikasi Mobile | 3 | 3
124150103 | Sari               | IF25-21012 | Basis Data                   | 3 | 3

-- Total SKS per mahasiswa di atas 6 (GROUP BY + HAVING): 2 baris
124140125 | Afnan Imadurrosyad | 9
124140101 | Rani               | 9
```

## Bagian 2: SQLAlchemy: Tabel Menjadi Class

`database.py` dilengkapi fungsi `get_db()` (membuka `Session(engine)`, yield,
lalu menutup). `models.py` berisi class `Matkul` (id, kode, nama, sks, dengan
CHECK sks 1 sampai 6). `coba.py` dijalankan dari folder `bagian2`:

```
===== JALAN PERTAMA =====
Mata kuliah SKS 3 (urut nama):
- IF25-21012 | Basis Data | 3 SKS
- IF25-21020 | Jaringan Komputer | 3 SKS
- IF25-22017 | Pengembangan Aplikasi Mobile | 3 SKS
- IF25-22014 | Pengembangan Aplikasi Web | 3 SKS
Ditambahkan: IF25-22021 Kecerdasan Buatan (3 SKS).
Jumlah baris IF25-22021 di basis data: 1

===== JALAN KEDUA =====
Mata kuliah SKS 3 (urut nama):
- IF25-21012 | Basis Data | 3 SKS
- IF25-21020 | Jaringan Komputer | 3 SKS
- IF25-22021 | Kecerdasan Buatan | 3 SKS
- IF25-22017 | Pengembangan Aplikasi Mobile | 3 SKS
- IF25-22014 | Pengembangan Aplikasi Web | 3 SKS
IF25-22021 sudah ada, tidak ditambah lagi.
Jumlah baris IF25-22021 di basis data: 1
```

Cek di psql: tabel `matkul` berisi 6 baris (5 seed + Kecerdasan Buatan).
Data tetap ada karena tersimpan di PostgreSQL dan skrip memeriksa kode dulu
sebelum menambah, jadi jalan kedua tidak menduplikasi.

Soal 2.4 — varian `coba.py` tanpa `db.commit()` (salinan sementara di /tmp,
tidak di-commit; menambah IF25-22022 Sistem Operasi):

```
Ditambahkan: IF25-22022 Sistem Operasi (3 SKS).
Jumlah baris IF25-22022 di basis data: 1     <- terlihat di dalam sesi itu sendiri
```

Cek di psql sesudah skrip selesai:

```
SELECT kode, nama FROM matkul WHERE kode='IF25-22022';  -> (0 rows)
SELECT COUNT(*) FROM matkul;                            -> 6
```

Tanpa `db.commit()`, baris hanya terlihat di dalam sesi itu sendiri lalu
di-rollback saat sesi ditutup, jadi tidak tersimpan.

API Bagian 2 (port 8000, `uvicorn app.main:app`):

```
GET /        -> 200 {"pesan": "API KRS berjalan"}
GET /matkul  -> 200, 6 baris
POST /matkul {"kode":"IF25-22022","nama":"Sistem Operasi","sks":3}
             -> 201 {"kode":"IF25-22022","nama":"Sistem Operasi","sks":3}
POST /matkul (kode sama sekali lagi)
             -> 409 {"detail": "Kode sudah ada"}
GET /matkul  -> 200, 7 baris
```

## Bagian 3: Alembic dan Akses PostgreSQL dari FastAPI

`alembic init alembic`; `alembic/env.py` membaca `DATABASE_URL` dari `.env`
dan memakai `Base.metadata` dari `app.models` untuk autogenerate.

Migrasi 1 — `b8678f7c31c3_buat_tabel_matkul.py` (autogenerate, basis data
`p12_bagian3` masih kosong):

```python
op.create_table('matkul',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('kode', sa.String(length=12), nullable=False),
    sa.Column('nama', sa.String(), nullable=False),
    sa.Column('sks', sa.Integer(), nullable=False),
    sa.CheckConstraint('sks BETWEEN 1 AND 6', name='sks_1_sampai_6'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('kode'))
```

`alembic upgrade head` membuat tabel; `\d matkul` menampilkan keempat kolom
plus check `sks_1_sampai_6`.

Migrasi 2 — `02c368a1825c_tambah_kolom_deskripsi.py` (autogenerate setelah
kolom `deskripsi` ditambahkan ke model):

```python
op.add_column('matkul', sa.Column('deskripsi', sa.Text(), nullable=True))
```

`alembic upgrade head` menambahkan kolom; `\d matkul` menampilkan kolom
`deskripsi` (text, nullable); `alembic_version` = `02c368a1825c`.

API Bagian 3 (port 8000; data awal 5 baris seed yang sama):

```
GET /                              -> 200 {"pesan": "API KRS berjalan"}
GET /matkul                        -> 200, 5 baris (dengan deskripsi: null)
GET /matkul/IF25-21012             -> 200 {"kode":"IF25-21012","nama":"Basis Data","sks":3,"deskripsi":null}
GET /matkul/IF99-99999             -> 404 {"detail": "Mata kuliah tidak ditemukan"}
POST /matkul IF25-22021 Kecerdasan Buatan (deskripsi "Mata kuliah pilihan")
                                   -> 201
POST /matkul (kode sama)           -> 409 {"detail": "Kode sudah ada"}
POST /matkul SKS 9                 -> 422 loc ["body","sks"],
                                     msg "Input should be less than or equal to 6"
PUT /matkul/IF25-22021 (sks 2, deskripsi "Diubah")
                                   -> 200
PUT /matkul/IF99-99999             -> 404 {"detail": "Mata kuliah tidak ditemukan"}
DELETE /matkul/IF25-22021          -> 204 (tanpa isi)
DELETE /matkul/IF25-22021 (lagi)   -> 404 {"detail": "Mata kuliah tidak ditemukan"}
GET /halo/Afnan                    -> 200 {"pesan": "Halo, Afnan!"}
GET /docs                          -> 200
```

Uji restart (soal 3.4):

```
POST /matkul IF25-22022 Sistem Operasi (deskripsi "Bukti restart") -> 201
GET /matkul sebelum restart -> 6 kode: IF25-21012, IF25-21020, IF25-21099,
  IF25-22014, IF25-22017, IF25-22022
Server dimatikan (percobaan pertama salah mematikan PID pembungkus nohup,
server lama masih jalan; uji diulang dengan mematikan PID uvicorn yang benar,
curl sesudahnya gagal: server benar-benar mati).
Server dinyalakan lagi (uvicorn baru, "Application startup complete").
GET /matkul sesudah restart -> 6 baris, termasuk
  {"kode":"IF25-22022","nama":"Sistem Operasi","sks":3,"deskripsi":"Bukti restart"}
```

Berbeda dengan P11 (list Python), data tetap ada setelah restart karena
tersimpan di PostgreSQL.

Catatan /docs: `GET /docs` membalas 200, tetapi tangkapan layar dengan
headless shell keluar kosong karena Swagger UI memuat bundle JavaScript dari
`cdn.jsdelivr.net`, dan CDN itu tidak dapat dijangkau dari VM ini (curl ke
jsdelivr habis waktu; unpkg dan PyPI dapat dijangkau). Tangkapan /docs untuk
Bagian 4 diambil dengan bundle yang disajikan lokal (lihat Bagian 4).

## Bagian 4: Studi Kasus: Website UTS dengan PostgreSQL

Tabel `kategori` dan `item` (tema web UTS: Koleksi wisata Lampung).
Migrasi Alembic `a24cb07e2c16_buat_tabel_kategori_dan_item.py` (autogenerate):

```
List of relations: alembic_version, item, kategori
kategori: id integer PK, nama varchar(100) UNIQUE NOT NULL
item: id integer PK, judul varchar(200), kabupaten varchar(100),
  harga_tiket integer, jam_buka varchar(50),
  kategori_id integer FK -> kategori(id) ON DELETE RESTRICT
```

Seed (`python -m api.seed_wisata`): `Kategori: 10, Item: 10`. Tiap kategori
memiliki 1 item (Air Terjun, Danau, Gunung, Hutan & Konservasi,
Landmark & Budaya, Pantai, Pantai & Selancar, Pulau & Snorkeling,
Taman Nasional, Wisata Bahari).

API Bagian 4 (port 8001):

```
GET /                              -> 200 {"pesan": "API Wisata Lampung berjalan"}
GET /kategori                      -> 200, 10 kategori
GET /item                          -> 200, 10 item
  [0] {"id":1,"judul":"Pulau Pahawang","kabupaten":"Pesawaran",
       "harga_tiket":10000,"jam_buka":"06:00 - 18:00","kategori":"Pulau & Snorkeling"}
GET /item/1                        -> 200 (Pulau Pahawang)
GET /item/99                       -> 404 {"detail": "Item tidak ditemukan"}
POST /item Pantai Klara (kategori_id 5)
                                   -> 201 {"id":11,"judul":"Pantai Klara",...,"kategori":"Pantai"}
POST /item (kategori_id 99)        -> 404 {"detail": "Kategori tidak ditemukan"}
PUT /item/11 (harga_tiket 7500)    -> 200
PUT /item/99                       -> 404 {"detail": "Item tidak ditemukan"}
DELETE /item/11                    -> 204
DELETE /item/11 (lagi)             -> 404 {"detail": "Item tidak ditemukan"}
GET /item (akhir)                  -> 200, 10 item
GET /docs                          -> 200
GET /openapi.json                  -> title "API Wisata Lampung",
  paths: /, /item, /item/{item_id}, /kategori
```

Halaman web (soal 4.3) — kode UTS asli di `bagian4/web-uts/` (React + Vite
dari repo `afnImadurrosyad/uts-paw`), dijalankan dengan Vite dev server di
port 3001 dan diuji dengan browser (Playwright + Chromium).

Yang diubah dari kode UTS asli (halaman, komponen, gaya, dan rute tidak
diubah):
- `src/context/KoleksiProvider.jsx` ditulis ulang: memuat `GET /kategori`
  dan `GET /item` dari API, `tambah` lewat POST /item, `hapus` lewat
  DELETE /item/{id}; `harga_tiket`/`jam_buka` dipetakan ke
  `hargaTiket`/`jamBuka`, `kategori` berupa nama.
- `src/pages/Tambah.jsx`: pilihan kategori diambil dari daftar kategori
  API (sebelumnya 5 pilihan tetap); simpan menunggu POST selesai sebelum
  pindah halaman; harga tiket divalidasi sebagai angka.
- `src/pages/Detail.jsx`: hapus menunggu DELETE selesai sebelum pindah
  halaman.
- Dihapus: `src/hooks/useLocalStorage.js` dan `public/data/koleksi.json`
  (tidak lagi dipakai).

Hasil uji browser (9 Des 2026):

```
Beranda: Ada 10 tugas dalam 10 kategori.
Kartu awal: 10
Judul: ['Pulau Pahawang', 'Taman Nasional Way Kambas', 'Gunung Anak Krakatau',
  'Teluk Kiluan', 'Pantai Mutun', 'Menara Siger', 'Danau Ranau',
  'Pantai Tanjung Setia', 'Air Terjun Way Lalaan',
  'Taman Nasional Bukit Barisan Selatan']
Statistik: 10 baris kategori, total 10
Kartu sesudah tambah (Pantai Klara lewat formulir): 11
API /item sesudah tambah: 11
Detail Pantai Klara: Kategori Pantai, Kabupaten/Kota Pesawaran,
  Harga Tiket 5000, Jam Buka 07:00 - 18:00
Kartu sesudah hapus: 10
API /item sesudah hapus: 10
```

`npm test` (vitest, 1 test bawaan UTS): 1 passed. Tangkapan layar ada di
`bagian4/web-awal.png` dan `bagian4/web-tambah.png`.

Uji restart (soal 4.4):

```
POST /item Pantai Klara -> 201, id 13
GET /item sebelum restart -> 11 item
Server dimatikan. Cek di psql saat server mati:
  SELECT COUNT(*) FROM item; -> 11
  SELECT judul FROM item WHERE judul='Pantai Klara'; -> Pantai Klara
Server dinyalakan lagi.
GET /item sesudah restart -> 11 item, termasuk Pantai Klara
Item uji dihapus (DELETE 204); GET /item kembali 10 item.
```

Tangkapan /docs (`bagian4/docs.png`) diambil dengan Playwright: permintaan ke
`cdn.jsdelivr.net` dialihkan ke berkas Swagger UI lokal yang diunduh dari
unpkg (isi sama), karena jsdelivr tidak dapat dijangkau dari VM ini.
Halaman /docs menampilkan "API Wisata Lampung" dengan 7 endpoint
(GET /, GET /kategori, GET /item, POST /item, GET /item/{item_id},
PUT /item/{item_id}, DELETE /item/{item_id}).

PDF `bagian4/124140125_TUGAS3_PEMWEB.pdf` (241.287 byte, 3 halaman)
berisi tautan repo, diagram tabel, tangkapan /docs, bukti restart, dan
tangkapan halaman web UTS asli; diverifikasi dengan pypdf (teks ketiga
halaman terbaca) dan render halaman 3 dengan pdftoppm (dua tangkapan
web tampil).

## Catatan

- Klik "Execute" di /docs tidak dilakukan lewat browser; endpoint yang sama
  diuji lewat curl (semua respons di atas). Halaman /docs sendiri
  diverifikasi membalas HTTP 200.
- Basis data sempat hilang: cluster PostgreSQL 16 di VM ini kosong saat
  pekerjaan ini dimulai (9 Des 2026), jadi role `p12` dan ketiga basis
  data dibuat ulang dari artefak repo (schema.sql + seed.sql + query.sql
  untuk `krs_124140125`, migrasi Alembic untuk `p12_bagian3` dan
  `wisata_124140125`, `seed_wisata.py` untuk wisata). Hasilnya sama dengan
  bukti uji sebelumnya (KRS 9 baris, Afnan 9 SKS; wisata 10 kategori +
  10 item). Tabel `matkul` Bagian 3 dibuat ulang lewat migrasi dalam
  keadaan kosong (baris uji API sebelumnya tidak dipulihkan karena hanya
  data uji).
- Berkas `.env` (berisi `DATABASE_URL` dan kata sandi basis data lokal)
  tidak pernah di-commit; yang di-commit hanya `.env.example`.
