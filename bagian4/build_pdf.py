"""Bangun ulang 124140125_TUGAS3_PEMWEB.pdf (3 halaman).

Isi: tautan repo, diagram tabel, tangkapan /docs, bukti data setelah
restart, dan tangkapan halaman web UTS asli yang tersambung ke API.
Jalankan dari folder bagian4/:  python build_pdf.py
Membutuhkan fpdf2 + Pillow dan berkas docs.png, web-awal.png, web-tambah.png.
"""
from fpdf import FPDF

DIR = "/home/hatch/workspace/praktikum-12-paw/bagian4"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_M = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
OUT = DIR + "/124140125_TUGAS3_PEMWEB.pdf"


class PDF(FPDF):
    def header(self):
        pass

    def footer(self):
        self.set_y(-15)
        self.set_font("sans", "", 8)
        self.cell(0, 10, f"Halaman {self.page_no()}", align="C")


pdf = PDF(format="A4", unit="mm")
pdf.set_margins(15, 15, 15)
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_font("sans", "", FONT)
pdf.add_font("sans", "B", FONT_B)
pdf.add_font("mono", "", FONT_M)


def judul(teks):
    pdf.set_font("sans", "B", 13)
    pdf.multi_cell(0, 7, teks)
    pdf.ln(2)


def sub(teks):
    pdf.set_font("sans", "B", 11)
    pdf.multi_cell(0, 6, teks)
    pdf.ln(1)


def isi(teks):
    pdf.set_font("sans", "", 10)
    pdf.multi_cell(0, 5.5, teks)
    pdf.ln(1)


def kode(teks):
    pdf.set_font("mono", "", 9)
    pdf.multi_cell(0, 5, teks)
    pdf.ln(1)


# ---- Halaman 1: identitas, tautan repo, diagram tabel ----
pdf.add_page()
judul("TUGAS 3 PEMWEB \u2014 Studi Kasus Website UTS dengan PostgreSQL")
isi("Nama: Afnan Imadurrosyad\nNIM: 124140125\nKelas: RB \u2014 Pengembangan Aplikasi Web (IF25-22014), Praktikum 12, Sesi 62")
sub("1. Tautan repo")
isi("Repo latihan: https://github.com/afnImadurrosyad/praktikum-12-paw\n"
    "Kode Bagian 4 ada di folder bagian4/ (API di api/, halaman web di web-uts/ "
    "yang memakai kode UTS asli dari repo afnImadurrosyad/uts-paw).")
sub("2. Diagram tabel")
isi("Tema web UTS: Koleksi wisata Lampung (10 destinasi). Satu kategori punya banyak item.")
sub("kategori")
kode("Kolom  Tipe          Keterangan\n"
     "id     INTEGER       PRIMARY KEY\n"
     "nama   VARCHAR(100)  UNIQUE, NOT NULL")
sub("item")
kode("Kolom        Tipe          Keterangan\n"
     "id           INTEGER       PRIMARY KEY\n"
     "judul        VARCHAR(200)  NOT NULL\n"
     "kabupaten    VARCHAR(100)  NOT NULL\n"
     "harga_tiket  INTEGER       NOT NULL\n"
     "jam_buka     VARCHAR(50)   NOT NULL\n"
     "kategori_id  INTEGER       FOREIGN KEY -> kategori(id), ON DELETE RESTRICT")
isi("Relasi: kategori 1 \u2014 * item. Skema dibuat lewat migrasi Alembic "
    "(a24cb07e2c16_buat_tabel_kategori_dan_item.py), basis data wisata_124140125. "
    "Data awal: 10 kategori dan 10 item.")

# ---- Halaman 2: tangkapan /docs + bukti restart ----
pdf.add_page()
sub("3. Tangkapan /docs (API Wisata Lampung)")
isi("Endpoint: GET /, GET /kategori, GET /item, POST /item, GET /item/{item_id}, "
    "PUT /item/{item_id}, DELETE /item/{item_id}.")
pdf.image(DIR + "/docs.png", w=160)
pdf.ln(2)
sub("4. Bukti data setelah restart")
isi("Uji restart server API (port 8001), 8 Des 2026:")
kode('POST /item {"judul":"Pantai Klara","kabupaten":"Pesawaran",\n'
     '  "harga_tiket":5000,"jam_buka":"07:00 - 18:00","kategori_id":5}\n'
     "  -> HTTP 201, id 13\n"
     "GET /item sebelum restart  -> 11 item\n"
     "Server dimatikan. Cek langsung di psql saat server mati:\n"
     "  SELECT COUNT(*) FROM item;  -> 11\n"
     "  SELECT judul FROM item WHERE judul='Pantai Klara';  -> Pantai Klara\n"
     "Server dinyalakan lagi.\n"
     "GET /item sesudah restart  -> 11 item, termasuk Pantai Klara\n"
     "Item uji lalu dihapus (DELETE -> 204); GET /item kembali 10 item.")
isi("Berbeda dengan P11 (list Python, data hilang saat server mati), data di sini "
    "tersimpan di PostgreSQL sehingga tetap ada setelah restart.")

# ---- Halaman 3: halaman web UTS asli tersambung ke API ----
pdf.add_page()
sub("5. Halaman web UTS memakai fetch ke API")
isi("Halaman web memakai kode UTS asli (web-uts/, React + Vite dari repo "
    "afnImadurrosyad/uts-paw). KoleksiProvider memuat data dengan "
    'fetch("http://localhost:8001/item") dan fetch("http://localhost:8001/kategori"), '
    "formulir tambah mengirim POST ke API, dan hapus mengirim DELETE. "
    "Tidak lagi memakai localStorage atau koleksi.json.")
pdf.image(DIR + "/web-awal.png", w=140)
pdf.ln(2)
isi("Halaman Koleksi: 10 kartu destinasi dibaca dari API.")
pdf.image(DIR + "/web-tambah.png", w=140)
pdf.ln(2)
isi("Sesudah tambah Pantai Klara lewat formulir: 11 kartu; item uji lalu dihapus "
    "dan kembali 10 kartu (diuji 9 Des 2026 dengan browser).")

pdf.output(OUT)
print("PDF ditulis:", OUT)
