"""Bangun ulang 124140125_TUGAS3_PEMWEB.pdf (Tugas 3 Praktikum 12).

GAYA: meniru Lembar Hands-on Pertemuan 12 dari repo mata kuliah
(02 Hands-on/P12 - PostgreSQL - Hands-on/Lembar Hands-on P12.pdf):
banner hitam, tabel emas "Isi / Keterangan", kotak soal krem, judul
bagian besar dengan garis emas-merah, footer bilah emas. Logo ITERA
diambil dari berkas referensi yang sama (itera-logo.png).

Isi: tautan repo, diagram tabel, tangkapan /docs, bukti data setelah
restart, dan tangkapan halaman web UTS asli yang tersambung ke API.
Isi sama dengan versi sebelumnya; hanya tampilannya yang diubah.

Jalankan dari folder bagian4/:  python build_pdf.py
Membutuhkan fpdf2 + Pillow dan berkas itera-logo.png, docs.png,
web-awal.png, web-tambah.png.
"""
from fpdf import FPDF

DIR = "/home/hatch/workspace/praktikum-12-paw/bagian4"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_M = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT_MB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
OUT = DIR + "/124140125_TUGAS3_PEMWEB.pdf"

# Palet warna (disampling dari Lembar Hands-on P12)
GOLD = (192, 160, 64)
GOLD_DARK = (122, 95, 16)
RED = (224, 32, 32)
CREAM = (246, 237, 207)
BLACK = (20, 18, 13)
INK = (35, 32, 28)
GRAY = (110, 105, 95)
LINE = (205, 195, 165)
CODEBG = (243, 242, 238)

W = 180  # lebar konten (A4, margin 15)
TRIGGER = 283  # 297 - 14 (batas bawah konten)


class PDF(FPDF):
    def header(self):
        if self.page_no() == 0:
            return
        self.set_y(9)
        self.set_x(15)
        self.set_font("sans", "B", 9)
        self.set_text_color(*GOLD_DARK)
        t1 = "Laporan Tugas 3 Pertemuan 12"
        self.cell(self.get_string_width(t1) + 1, 5, t1)
        self.set_font("sans", "", 9)
        self.set_text_color(*INK)
        self.cell(0, 5, " Basis Data PostgreSQL")
        self.set_draw_color(*GOLD)
        self.set_line_width(0.4)
        self.line(15, 14, 195, 14)
        self.set_y(16)

    def footer(self):
        self.set_y(-12)
        self.set_fill_color(*GOLD)
        self.rect(15, 285, 180, 7, style="F")
        self.set_xy(17, 285.8)
        self.set_font("sans", "", 7.5)
        self.set_text_color(*INK)
        self.cell(0, 5, f"Pengembangan Aplikasi Web, Teknik Informatika ITERA \u00b7 Halaman {self.page_no()}")


pdf = PDF(format="A4", unit="mm")
pdf.set_margins(15, 16, 15)
pdf.set_auto_page_break(auto=True, margin=14)
pdf.add_font("sans", "", FONT)
pdf.add_font("sans", "B", FONT_B)
pdf.add_font("mono", "", FONT_M)
pdf.add_font("mono", "B", FONT_MB)


def nlines(text, font, style, size, width, lh):
    pdf.set_font(font, style, size)
    return len(pdf.multi_cell(width, lh, text, dry_run=True, output="LINES"))


def ensure_space(h):
    if pdf.get_y() + h > TRIGGER:
        pdf.add_page()


def rule_gold_red(x, y, w_gold=12, w_red=5, h=1.1):
    pdf.set_fill_color(*GOLD)
    pdf.rect(x, y, w_gold, h, style="F")
    pdf.set_fill_color(*RED)
    pdf.rect(x + w_gold, y, w_red, h, style="F")


def section(title):
    ensure_space(14)
    pdf.set_font("sans", "B", 13)
    pdf.set_text_color(*INK)
    pdf.multi_cell(0, 7.5, title, new_x="LMARGIN", new_y="NEXT")
    y = pdf.get_y()
    rule_gold_red(15, y + 0.5)
    pdf.set_y(y + 3.5)
    pdf.ln(0.5)


def subcpmk(text):
    pdf.set_font("sans", "B", 8)
    pdf.set_text_color(*GOLD_DARK)
    pdf.multi_cell(0, 4.2, text, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(0.5)


def qbox(title, body, mono=None):
    """Kotak gaya soal: header krem + isi, dengan blok mono opsional."""
    pad = 3
    inner = W - 2 * pad
    bh = nlines(body, "sans", "", 9.2, inner, 5.0) * 5.0
    mh = 0
    mlines = 0
    if mono:
        mlines = nlines(mono, "mono", "", 8.5, inner, 4.4)
        mh = mlines * 4.4 + 4
    total = 7 + 1.5 + bh + (mh + 2 if mono else 0) + 2
    ensure_space(total)
    y0 = pdf.get_y()
    pdf.set_draw_color(*LINE)
    pdf.set_line_width(0.3)
    pdf.rect(15, y0, W, total, style="D")
    pdf.set_fill_color(*CREAM)
    pdf.rect(15, y0, W, 7, style="F")
    pdf.set_xy(15 + pad, y0 + 1)
    pdf.set_font("sans", "B", 10)
    pdf.set_text_color(*INK)
    pdf.cell(inner, 5.5, title)
    pdf.set_xy(15 + pad, y0 + 7 + 1.5)
    pdf.set_font("sans", "", 9.2)
    pdf.multi_cell(inner, 5.0, body, new_x="LMARGIN", new_y="NEXT")
    if mono:
        y1 = pdf.get_y() + 1
        pdf.set_fill_color(*CODEBG)
        pdf.rect(15 + pad, y1, inner, mh, style="F")
        pdf.set_xy(15 + pad + 2, y1 + 2)
        pdf.set_font("mono", "", 8.5)
        pdf.set_text_color(*INK)
        pdf.multi_cell(inner - 4, 4.4, mono, new_x="LMARGIN", new_y="NEXT")
        pdf.set_y(y1 + mh + 1)
    pdf.set_y(y0 + total)
    pdf.ln(2)


def img_caption(path, w, caption):
    h = w * 900 / 1280
    ensure_space(h + 10)
    pdf.image(path, x=15 + (W - w) / 2, w=w)
    pdf.ln(1)
    pdf.set_font("sans", "", 8)
    pdf.set_text_color(*GRAY)
    pdf.multi_cell(0, 4, caption, align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)


def catatan_box(text):
    pad = 3
    inner = W - 2 * pad
    bh = nlines(text, "sans", "", 9.2, inner, 5.0) * 5.0
    total = 7 + 1.5 + bh + 2
    ensure_space(total)
    y0 = pdf.get_y()
    pdf.set_draw_color(*LINE)
    pdf.set_line_width(0.3)
    pdf.rect(15, y0, W, total, style="D")
    pdf.set_fill_color(*BLACK)
    pdf.rect(15, y0, W, 7, style="F")
    pdf.set_xy(15 + pad, y0 + 1)
    pdf.set_font("sans", "B", 10)
    pdf.set_text_color(*GOLD)
    pdf.cell(inner, 5.5, "Catatan")
    pdf.set_xy(15 + pad, y0 + 7 + 1.5)
    pdf.set_font("sans", "", 9.2)
    pdf.set_text_color(*INK)
    pdf.multi_cell(inner, 5.0, text, new_x="LMARGIN", new_y="NEXT")
    pdf.set_y(y0 + total)
    pdf.ln(2)


# ================= Halaman 1 =================
pdf.add_page()

# Baris logo
y0 = pdf.get_y()
pdf.image(DIR + "/itera-logo.png", x=15, y=y0, h=11)
pdf.set_xy(29, y0 + 0.5)
pdf.set_font("sans", "B", 11)
pdf.set_text_color(*INK)
pdf.cell(0, 6, "Program Studi Teknik Informatika")
pdf.set_xy(29, y0 + 6.5)
pdf.set_font("sans", "", 9)
pdf.cell(0, 5, "Institut Teknologi Sumatera")
# Segel lingkaran kanan (garis emas + wajik kecil)
pdf.set_draw_color(*GOLD)
pdf.set_line_width(0.4)
pdf.circle(188, y0 + 5.5, 5.5, style="D")
pdf.set_fill_color(*GOLD)
cx, cy = 188, y0 + 5.5
pdf.polygon([(cx, cy - 3), (cx + 3, cy), (cx, cy + 3), (cx - 3, cy)], style="F")
pdf.set_y(y0 + 13)
pdf.ln(3)

# Banner hitam
by = pdf.get_y()
BH = 46
pdf.set_fill_color(*BLACK)
pdf.rect(15, by, W, BH, style="F")
pdf.set_fill_color(*RED)
pdf.rect(15, by, 2.5, BH, style="F")
bx = 22
pdf.set_xy(bx, by + 3)
pdf.set_font("sans", "B", 8.5)
pdf.set_text_color(*GOLD)
pdf.cell(0, 4.5, "IF25-22014 PENGEMBANGAN APLIKASI WEB")
pdf.set_xy(bx, by + 7.5)
pdf.set_font("sans", "", 10.5)
pdf.cell(0, 5.5, "Laporan Tugas 3 Pertemuan 12")
pdf.set_xy(bx, by + 13)
pdf.set_font("sans", "B", 20)
pdf.set_text_color(255, 255, 255)
pdf.cell(0, 10, "Basis Data PostgreSQL")
rule_gold_red(bx, by + 24.5)
pdf.set_xy(bx, by + 27.5)
pdf.set_font("sans", "", 8.5)
pdf.set_text_color(*GOLD)
pdf.cell(0, 4.5, "Studi kasus Website UTS dengan PostgreSQL. Kode lengkap ada di repo praktikum-12-paw, folder bagian4/.")
pdf.set_xy(bx, by + 32.5)
pdf.set_font("sans", "B", 9.5)
pdf.set_text_color(255, 255, 255)
pdf.cell(0, 5, "Afnan Imadurrosyad \u00b7 NIM 124140125")
pdf.set_xy(bx, by + 38)
pdf.set_font("sans", "", 8)
pdf.cell(0, 4.5, "Pengembangan Aplikasi Web, Tahun 2026")
pdf.set_y(by + BH)
pdf.ln(3)

# Tabel Isi / Keterangan
rows = [
    ("Nama dan NIM", "Afnan Imadurrosyad, 124140125"),
    ("Nilai A", "5 (digit terakhir NIM)"),
    ("Nilai B", "2 (digit kedua dari belakang NIM)"),
    ("Sub-CPMK", "12.1 Menerapkan SQL untuk membuat, mengisi, dan menghubungkan tabel di PostgreSQL; "
                 "12.2 Menerapkan SQLAlchemy dan Alembic untuk FastAPI ke PostgreSQL"),
    ("Alat", "PostgreSQL, psql, Python venv dengan FastAPI, SQLAlchemy, psycopg, dan Alembic"),
]
pdf.set_fill_color(*GOLD)
pdf.set_font("sans", "B", 10)
pdf.set_text_color(*INK)
pdf.set_x(15)
pdf.cell(42, 7, "Isi", fill=True)
pdf.cell(138, 7, "Keterangan", fill=True, new_x="LMARGIN", new_y="NEXT")
for label, value in rows:
    vh = nlines(value, "sans", "", 9, 134, 5.0) * 5.0 + 2
    rh = max(6, vh)
    y0 = pdf.get_y()
    pdf.set_xy(15, y0 + 1)
    pdf.set_font("sans", "", 9)
    pdf.set_text_color(*INK)
    pdf.cell(42, 5, label)
    pdf.set_xy(59, y0 + 1)
    pdf.multi_cell(134, 5.0, value, new_x="LMARGIN", new_y="NEXT")
    pdf.set_draw_color(*LINE)
    pdf.set_line_width(0.2)
    pdf.line(15, y0 + rh, 195, y0 + rh)
    pdf.set_y(y0 + rh)
pdf.set_fill_color(*RED)
pdf.rect(15, pdf.get_y(), W, 0.8, style="F")
pdf.ln(3)

# Kotak Tentang laporan (gaya kotak "Aturan")
tentang = ("Laporan ini mendokumentasikan pengerjaan Tugas 3 Praktikum 12: tautan repo, diagram tabel "
           "kategori dan item, tangkapan /docs API Wisata Lampung, tangkapan halaman web UTS asli yang "
           "tersambung ke API, dan bukti data tetap ada setelah server dimatikan lalu dinyalakan lagi. "
           "Semua bukti diambil dari pengujian langsung.\n"
           "Repo latihan: https://github.com/afnImadurrosyad/praktikum-12-paw \u2014 kode Bagian 4 ada di "
           "folder bagian4/ (API di api/, halaman web di web-uts/ dari repo afnImadurrosyad/uts-paw).")
pad = 3
inner = W - 2 * pad
th = nlines(tentang, "sans", "", 9.2, inner, 5.0) * 5.0
total = 7 + 2 + th + 2
y0 = pdf.get_y()
pdf.set_draw_color(*LINE)
pdf.set_line_width(0.3)
pdf.rect(15, y0, W, total, style="D")
pdf.set_fill_color(*GOLD)
pdf.rect(15, y0, W, 7, style="F")
pdf.set_xy(15 + pad, y0 + 1)
pdf.set_font("sans", "B", 10)
pdf.set_text_color(*INK)
pdf.cell(inner, 5.5, "Tentang laporan")
pdf.set_xy(15 + pad, y0 + 7 + 2)
pdf.set_font("sans", "", 9.2)
pdf.multi_cell(inner, 5.0, tentang, new_x="LMARGIN", new_y="NEXT")
pdf.set_y(y0 + total)
pdf.set_fill_color(*RED)
pdf.rect(15, pdf.get_y(), W, 0.8, style="F")
pdf.ln(3)

# ================= Bagian 1 =================
section("Bagian 1 \u2014 Basis Data dan Query SQL")
subcpmk("SUB-CPMK 12.1")
qbox("1.1 Basis data krs_124140125",
     "PostgreSQL 16 dipasang di VM; basis data krs_124140125 dibuat beserta pengguna sendiri. "
     "schema.sql membuat tabel mahasiswa, matkul, dan krs; seed.sql mengisi 3 mahasiswa, 5 mata kuliah, "
     "dan 6 baris krs.")
qbox("1.2 Data diri dan KRS",
     "Saya menambahkan diri saya ke tabel mahasiswa (NIM 124140125, Afnan Imadurrosyad), lalu mengambil "
     "tiga mata kuliah semester 3 (IF25-22014, IF25-22017, IF25-21012) lewat INSERT ke tabel krs. "
     "Perintah tersimpan di bagian1/query.sql; psql membalas INSERT 0 1 dan INSERT 0 3.")
qbox("1.3 KRS lengkap dengan JOIN",
     "Query menggabungkan krs, mahasiswa, dan matkul dengan JOIN, difilter semester 3 dan diurutkan per "
     "nama mahasiswa. Hasilnya 9 baris: saya 3 mata kuliah, Rani 3, Bima 2, Sari 1.")
qbox("1.4 Total SKS dengan GROUP BY dan HAVING",
     "KRS dikelompokkan per mahasiswa dengan GROUP BY, SKS dijumlahkan, lalu disaring yang totalnya di "
     "atas 6 dengan HAVING. Hasilnya 2 mahasiswa: saya (9 SKS) dan Rani (9 SKS).")

# ================= Bagian 2 =================
section("Bagian 2 \u2014 SQLAlchemy")
subcpmk("SUB-CPMK 12.2")
qbox("2.1 database.py dan model Matkul",
     "database.py dilengkapi fungsi get_db() yang membuka Session(engine), yield, lalu menutupnya. "
     "models.py berisi class Matkul untuk tabel matkul: id, kode (unik), nama, dan sks (1 sampai 6).")
qbox("2.2 coba.py",
     "coba.py mengambil mata kuliah dengan sks == 3 dan mengurutkannya per nama. Hasilnya: Basis Data, "
     "Jaringan Komputer, Pengembangan Aplikasi Mobile, Pengembangan Aplikasi Web.")
qbox("2.3 Tambah dua kali",
     "Kecerdasan Buatan (IF25-22021, 3 SKS) ditambahkan di coba.py. Jalan pertama menambahkannya "
     "(Jumlah baris IF25-22021 di basis data: 1). Jalan kedua menampilkan \u201cIF25-22021 sudah ada, "
     "tidak ditambah lagi\u201d dan jumlahnya tetap 1. Data tetap ada karena tersimpan di PostgreSQL, "
     "bukan di list Python, dan skrip memeriksa kode dulu sebelum menambah.")
qbox("2.4 Tanpa db.commit()",
     "Varian coba.py tanpa db.commit() (salinan sementara, menambah Sistem Operasi IF25-22022): di dalam "
     "skrip barisnya terlihat (Jumlah baris IF25-22022 di basis data: 1), tetapi cek di psql sesudah "
     "skrip selesai menunjukkan 0 baris. Tanpa commit, transaksi di-rollback saat sesi ditutup sehingga "
     "data tidak tersimpan.")

# ================= Bagian 3 =================
section("Bagian 3 \u2014 Alembic dan API")
subcpmk("SUB-CPMK 12.2")
qbox("3.1 Migrasi pertama",
     "alembic init alembic; env.py diatur agar membaca DATABASE_URL dari .env dan memakai metadata model "
     "untuk autogenerate. Migrasi pertama b8678f7c31c3 berisi create_table untuk tabel matkul (id, kode, "
     "nama, sks, CHECK sks 1 sampai 6). alembic upgrade head membuat tabelnya.")
qbox("3.2 Kolom deskripsi",
     "Kolom deskripsi (teks, boleh kosong) ditambahkan ke model Matkul; alembic revision --autogenerate "
     "menghasilkan migrasi 02c368a1825c berisi op.add_column('matkul', sa.Column('deskripsi', sa.Text(), "
     "nullable=True)). Setelah alembic upgrade head, \\d matkul menampilkan kolom deskripsi dan "
     "alembic_version menjadi 02c368a1825c.")
qbox("3.3 API P11 pindah ke PostgreSQL",
     "List Python di API P11 diganti query SQLAlchemy ke PostgreSQL. GET /matkul membalas 5 baris dari "
     "basis data; POST /matkul membalas 201 untuk data baru dan 409 bila kode sudah ada. Pengayaan: PUT "
     "(200 bila ada, 404 bila kode tidak ada) dan DELETE (204 bila ada, 404 bila kode tidak ada).")
qbox("3.4 Bukti data setelah restart (API KRS)",
     "Sistem Operasi (IF25-22022) ditambahkan lewat API (201). Sebelum restart, GET /matkul menampilkan "
     "6 kode. Server dimatikan lalu dinyalakan lagi; GET /matkul tetap menampilkan 6 baris termasuk "
     "Sistem Operasi dengan deskripsi \u201cBukti restart\u201d.")

# ================= Bagian 4 =================
section("Bagian 4 \u2014 Website UTS dengan PostgreSQL")
subcpmk("SUB-CPMK 12.2")
qbox("4.1 Diagram tabel",
     "Tema web UTS: Koleksi wisata Lampung (10 destinasi). Satu kategori punya banyak item. "
     "Relasi: kategori 1 \u2014 * item. Skema dibuat lewat migrasi Alembic (a24cb07e2c16), basis data "
     "wisata_124140125. Data awal: 10 kategori dan 10 item.",
     mono=("kategori\n"
           "Kolom  Tipe          Keterangan\n"
           "id     INTEGER       PRIMARY KEY\n"
           "nama   VARCHAR(100)  UNIQUE, NOT NULL\n"
           "\n"
           "item\n"
           "Kolom        Tipe          Keterangan\n"
           "id           INTEGER       PRIMARY KEY\n"
           "judul        VARCHAR(200)  NOT NULL\n"
           "kabupaten    VARCHAR(100)  NOT NULL\n"
           "harga_tiket  INTEGER       NOT NULL\n"
           "jam_buka     VARCHAR(50)   NOT NULL\n"
           "kategori_id  INTEGER       FOREIGN KEY -> kategori(id), ON DELETE RESTRICT"))
qbox("4.2 API Wisata Lampung",
     "Migrasi Alembic a24cb07e2c16 membuat tabel kategori dan item. API menyediakan GET /kategori, "
     "GET /item, GET /item/{id}, POST /item (201; 404 bila kategori tidak ada), PUT /item/{id} (200; "
     "404 bila item tidak ada), dan DELETE /item/{id} (204; 404 bila item tidak ada).")
img_caption(DIR + "/docs.png", 105, "Gambar 1 \u2014 Tangkapan /docs API Wisata Lampung.")
qbox("4.3 Website UTS memakai fetch ke API",
     "Kode web UTS asli (web-uts/, React + Vite dari repo afnImadurrosyad/uts-paw) disambungkan ke API "
     "Bagian 4. KoleksiProvider memuat data dengan fetch ke GET /item dan GET /kategori, formulir tambah "
     "mengirim POST ke API, dan hapus mengirim DELETE. Tidak lagi memakai localStorage atau koleksi.json.")
img_caption(DIR + "/web-awal.png", 82, "Gambar 2 \u2014 Halaman Koleksi: 10 kartu destinasi dibaca dari API.")
img_caption(DIR + "/web-tambah.png", 82, "Gambar 3 \u2014 Sesudah tambah Pantai Klara lewat formulir: 11 kartu.")
qbox("4.4 Bukti data setelah restart (API Wisata)",
     "Uji restart server API (port 8001), 8 Des 2026. Item uji lalu dihapus (DELETE -> 204); "
     "GET /item kembali 10 item.",
     mono=('POST /item {"judul":"Pantai Klara","kabupaten":"Pesawaran",\n'
           '  "harga_tiket":5000,"jam_buka":"07:00 - 18:00","kategori_id":5}\n'
           "  -> HTTP 201, id 13\n"
           "GET /item sebelum restart  -> 11 item\n"
           "Server dimatikan. Cek langsung di psql saat server mati:\n"
           "  SELECT COUNT(*) FROM item;  -> 11\n"
           "  SELECT judul FROM item WHERE judul='Pantai Klara';  -> Pantai Klara\n"
           "Server dinyalakan lagi.\n"
           "GET /item sesudah restart  -> 11 item, termasuk Pantai Klara"))
catatan_box("Berbeda dengan P11 (list Python, data hilang saat server mati), data di sini tersimpan di "
            "PostgreSQL sehingga tetap ada setelah restart.")

pdf.output(OUT)
print("PDF ditulis:", OUT)
print("Halaman:", pdf.pages_count)
