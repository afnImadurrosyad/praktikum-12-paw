# Draf Jawaban — Tugas Praktikum Minggu 12 (Basis Data PostgreSQL)

> PENTING: Ini DRAF. Baca tiap draf di bawah ini, lalu tulis ulang dengan
> kata-kata kamu sendiri sebelum ditempel ke situs kuliah. Situs meminta
> soal kode ditempeli tautan commit spesifik (bukan hanya tautan repo) dan
> soal penjelasan ditulis dengan kalimat sendiri.

Repo: https://github.com/afnImadurrosyad/praktikum-12-paw

NIM: 124140125 — A = 5, B = 2. Basis data: `krs_124140125` (Bagian 1-2),
`p12_bagian3` (Bagian 3), `wisata_124140125` (Bagian 4).
Bukti pengujian lengkap ada di `BUKTI-UJI.md`.

Catatan: soal 1.1 tidak diberi tautan commit karena itu langkah persiapan
(membuat basis data dan menjalankan berkas starter), bukan kode yang ditulis;
tautan commit dipakai untuk soal yang kodenya ada di repo.

## Bagian 1: Basis Data di Aplikasi Web dan PostgreSQL

### 1.1 Buat basis data krs_NIM, jalankan schema.sql dan seed.sql

Draf: Saya memasang PostgreSQL 16, membuat basis data `krs_124140125`,
lalu menjalankan `schema.sql` (tabel mahasiswa, matkul, krs) dan `seed.sql`
(3 mahasiswa, 5 mata kuliah, 6 baris krs).

### 1.2 Tambahkan diri kalian ke tabel mahasiswa, lalu ambil tiga mata kuliah lewat INSERT ke krs

Tautan commit: https://github.com/afnImadurrosyad/praktikum-12-paw/commit/70b931c8b3ca9fdcb387c1109006ca535ba51031

Draf: Saya menambahkan diri saya ke tabel mahasiswa
(NIM 124140125, Afnan Imadurrosyad), lalu mengambil tiga mata kuliah
semester 3 (IF25-22014, IF25-22017, IF25-21012) lewat INSERT ke tabel krs.
Perintahnya tersimpan di `bagian1/query.sql`; psql membalas `INSERT 0 1`
dan `INSERT 0 3`.

### 1.3 Tulis query KRS lengkap semester 3 dengan JOIN tiga tabel

Tautan commit: https://github.com/afnImadurrosyad/praktikum-12-paw/commit/70b931c8b3ca9fdcb387c1109006ca535ba51031

Draf: Saya menulis query yang menggabungkan tabel krs, mahasiswa, dan
matkul dengan JOIN, difilter semester 3 dan diurutkan per nama mahasiswa.
Hasilnya 9 baris (saya 3 mata kuliah, Rani 3, Bima 2, Sari 1).

### 1.4 Tulis query total SKS per mahasiswa yang di atas 6, dengan GROUP BY dan HAVING

Tautan commit: https://github.com/afnImadurrosyad/praktikum-12-paw/commit/70b931c8b3ca9fdcb387c1109006ca535ba51031

Draf: Saya mengelompokkan KRS per mahasiswa dengan GROUP BY, menjumlahkan
SKS, lalu menyaring yang totalnya di atas 6 dengan HAVING. Hasilnya 2
mahasiswa: saya (9 SKS) dan Rani (9 SKS).

## Bagian 2: SQLAlchemy: Tabel Menjadi Class

### 2.1 Lengkapi database.py dan model Matkul di folder starter

Tautan commit: https://github.com/afnImadurrosyad/praktikum-12-paw/commit/b3ba291500922feada96af3c001fda2b1d9955e4

Draf: Saya melengkapi `database.py` dengan fungsi `get_db()` yang membuka
`Session(engine)`, yield, lalu menutupnya. Di `models.py` saya menulis
class `Matkul` untuk tabel matkul dengan kolom id, kode (unik), nama, dan
sks (1 sampai 6).

### 2.2 Tulis coba.py yang mencetak mata kuliah ber-SKS 3 urut nama

Tautan commit: https://github.com/afnImadurrosyad/praktikum-12-paw/commit/b3ba291500922feada96af3c001fda2b1d9955e4

Draf: `coba.py` mengambil mata kuliah dengan `sks == 3` dan mengurutkannya
per nama. Hasilnya: Basis Data, Jaringan Komputer, Pengembangan Aplikasi
Mobile, Pengembangan Aplikasi Web.

### 2.3 Tambahkan satu mata kuliah, jalankan dua kali, dan jelaskan mengapa data tetap ada

Tautan commit: https://github.com/afnImadurrosyad/praktikum-12-paw/commit/b3ba291500922feada96af3c001fda2b1d9955e4

Draf: Saya menambahkan Kecerdasan Buatan (IF25-22021, 3 SKS) di `coba.py`.
Jalan pertama menambahkannya ("Jumlah baris IF25-22021 di basis data: 1").
Jalan kedua menampilkan "IF25-22021 sudah ada, tidak ditambah lagi" dan
jumlahnya tetap 1. Data tetap ada karena tersimpan di PostgreSQL, bukan di
list Python, dan skrip memeriksa kode dulu sebelum menambah sehingga tidak
terduplikasi.

### 2.4 Hapus db.commit(), jalankan lagi, dan catat apa yang terjadi

Tautan commit: https://github.com/afnImadurrosyad/praktikum-12-paw/commit/b3ba291500922feada96af3c001fda2b1d9955e4

Draf: Saya mencoba varian `coba.py` tanpa `db.commit()` (salinan sementara,
menambah Sistem Operasi IF25-22022). Di dalam skrip, barisnya terlihat
("Jumlah baris IF25-22022 di basis data: 1"), tetapi cek di psql sesudah
skrip selesai menunjukkan 0 baris: tanpa commit, transaksi di-rollback saat
sesi ditutup sehingga data tidak tersimpan.

## Bagian 3: Alembic dan Akses PostgreSQL dari FastAPI

### 3.1 Inisialisasi Alembic dan buat migrasi pertama untuk tabel matkul

Tautan commit: https://github.com/afnImadurrosyad/praktikum-12-paw/commit/0ba8a64cc6853a72b02cbb98fe39e7f6ccf7f419

Draf: Saya menjalankan `alembic init alembic`, mengatur `env.py` agar
membaca `DATABASE_URL` dari `.env` dan memakai metadata model untuk
autogenerate. Migrasi pertama `b8678f7c31c3` berisi `create_table` untuk
tabel matkul (id, kode, nama, sks, CHECK sks 1 sampai 6). `alembic upgrade
head` membuat tabelnya.

### 3.2 Tambahkan kolom deskripsi, buat migrasi, baca berkasnya, lalu upgrade

Tautan commit: https://github.com/afnImadurrosyad/praktikum-12-paw/commit/0ba8a64cc6853a72b02cbb98fe39e7f6ccf7f419

Draf: Saya menambahkan kolom `deskripsi` (teks, boleh kosong) ke model
Matkul, lalu `alembic revision --autogenerate` menghasilkan migrasi
`02c368a1825c` yang isinya `op.add_column('matkul',
sa.Column('deskripsi', sa.Text(), nullable=True))`. Setelah `alembic
upgrade head`, `\d matkul` menampilkan kolom deskripsi dan
`alembic_version` menjadi `02c368a1825c`.

### 3.3 Ganti list di API P11 dengan GET dan POST /matkul dari PostgreSQL

Tautan commit: https://github.com/afnImadurrosyad/praktikum-12-paw/commit/0ba8a64cc6853a72b02cbb98fe39e7f6ccf7f419

Draf: Saya mengganti list Python di API P11 dengan query SQLAlchemy ke
PostgreSQL. `GET /matkul` membalas 5 baris dari basis data, `POST /matkul`
membalas 201 untuk data baru dan 409 bila kode sudah ada. Sebagai
pengayaan, saya menambahkan PUT (200 bila ada, 404 bila kode tidak ada)
dan DELETE (204 bila ada, 404 bila kode tidak ada).

### 3.4 Tambah lewat /docs, matikan server, nyalakan lagi, buktikan data masih ada

Tautan commit: https://github.com/afnImadurrosyad/praktikum-12-paw/commit/0ba8a64cc6853a72b02cbb98fe39e7f6ccf7f419

Draf: Saya menambahkan Sistem Operasi (IF25-22022) lewat API (201).
Sebelum restart, `GET /matkul` menampilkan 6 kode. Saya mematikan server,
lalu menyalakannya lagi; `GET /matkul` tetap menampilkan 6 baris termasuk
Sistem Operasi dengan deskripsi "Bukti restart". Berbeda dengan P11, data
tetap ada karena tersimpan di PostgreSQL.

## Bagian 4: Studi Kasus: Website UTS dengan PostgreSQL

### 4.1 Rancang tabel kategori dan item sesuai tema UTS kalian, dengan tipe kolom dan constraint

Tautan commit: https://github.com/afnImadurrosyad/praktikum-12-paw/commit/a769b58a32c2c856df6ec93da736df6bfd1f4db7

Draf: Tema web UTS saya adalah Koleksi wisata Lampung. Saya merancang dua
tabel: `kategori` (id PRIMARY KEY, nama VARCHAR(100) UNIQUE NOT NULL) dan
`item` (id PRIMARY KEY, judul, kabupaten, harga_tiket INTEGER, jam_buka,
kategori_id FOREIGN KEY ke kategori(id) ON DELETE RESTRICT). Satu kategori
punya banyak item.

### 4.2 Bangun API FastAPI dengan SQLAlchemy dan migrasi Alembic: GET, POST, PUT, DELETE item

Tautan commit: https://github.com/afnImadurrosyad/praktikum-12-paw/commit/a769b58a32c2c856df6ec93da736df6bfd1f4db7

Draf: Migrasi Alembic `a24cb07e2c16` membuat tabel kategori dan item, lalu
saya mengisinya dengan 10 kategori dan 10 destinasi. API "API Wisata
Lampung" menyediakan GET /kategori, GET /item, GET /item/{id}, POST /item
(201; 404 bila kategori tidak ada), PUT /item/{id} (200; 404 bila item
tidak ada), dan DELETE /item/{id} (204; 404 bila item tidak ada).

### 4.3 Website UTS memakai fetch ke API, tidak lagi localStorage

Tautan commit: https://github.com/afnImadurrosyad/praktikum-12-paw/commit/571355da4e08c431df68e8b9d720b1a0774344cd

Draf: Saya menyambungkan kode web UTS asli (web-uts/, React + Vite dari
repo uts-paw) ke API Bagian 4. KoleksiProvider sekarang memuat data dengan
fetch ke GET /item dan GET /kategori, formulir tambah mengirim POST ke API,
dan hapus mengirim DELETE. Saat saya mengisi Pantai Klara lewat formulir,
jumlah kartu menjadi 11; sesudah item uji dihapus, kembali 10. Data tidak
lagi disimpan di localStorage atau koleksi.json.

### 4.4 Kumpulkan NIM_TUGAS3_PEMWEB.pdf: tautan repo, diagram tabel, tangkapan /docs, bukti data setelah restart

Tautan commit (PDF dan tangkapan layar): https://github.com/afnImadurrosyad/praktikum-12-paw/commit/b032b566f30b0fbff2c64b4cc46a0ecd5555d479

Draf: PDF `124140125_TUGAS3_PEMWEB.pdf` (3 halaman) berisi tautan repo,
diagram tabel kategori dan item, tangkapan /docs API Wisata Lampung,
tangkapan halaman web UTS asli yang tersambung ke API, dan
bukti restart: saya menambah Pantai Klara (POST 201, id 13), mematikan
server, memeriksa di psql saat server mati (11 item, Pantai Klara masih
ada), menyalakan server lagi, dan `GET /item` tetap menampilkan 11 item
termasuk Pantai Klara.
