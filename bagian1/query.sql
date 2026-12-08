-- Praktikum 12, Bagian 1: Basis Data di Aplikasi Web dan PostgreSQL
-- Basis data: krs_124140125 (NIM 124140125, A = 5, B = 2)
-- Jalankan: psql -d krs_124140125 -f query.sql

-- Soal 1.1: tambah diri sendiri ke tabel mahasiswa, lalu ambil
-- tiga mata kuliah lewat INSERT ke krs (semester 3).
INSERT INTO mahasiswa (nim, nama)
VALUES ('124140125', 'Afnan Imadurrosyad');

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
SELECT m.id, k.id, 3
FROM mahasiswa m, matkul k
WHERE m.nim = '124140125'
  AND k.kode IN ('IF25-22014', 'IF25-22017', 'IF25-21012');

-- Soal 1.2: query KRS lengkap semester 3 dengan JOIN tiga tabel.
SELECT m.nim, m.nama AS mahasiswa, k.kode, k.nama AS mata_kuliah,
       k.sks, r.semester
FROM krs r
JOIN mahasiswa m ON m.id = r.mahasiswa_id
JOIN matkul k ON k.id = r.matkul_id
WHERE r.semester = 3
ORDER BY m.nama, k.kode;

-- Soal 1.3: total SKS per mahasiswa yang di atas 6,
-- dengan GROUP BY dan HAVING.
SELECT m.nim, m.nama, SUM(k.sks) AS total_sks
FROM krs r
JOIN mahasiswa m ON m.id = r.mahasiswa_id
JOIN matkul k ON k.id = r.matkul_id
GROUP BY m.nim, m.nama
HAVING SUM(k.sks) > 6
ORDER BY total_sks DESC;
