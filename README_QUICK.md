# 🔐 DSA Digital Signature System - Quick Start

## 🚀 Cara Menjalankan Sistem

### 1. Install Dependencies
```bash
cd /Users/ratukemala/kriptografi
pip install -r requirements.txt
```

### 2. Jalankan Web Application
```bash
python3 web_app.py
```

Atau dengan path Python lengkap:
```bash
/usr/local/bin/python3.13 web_app.py
```

### 3. Akses di Browser
Buka: **http://127.0.0.1:5000**

---

## 📊 Fitur Utama

### 1️⃣ **Generate Kunci DSA**
- Ukuran kunci: 1024, 2048 (default), atau 3072 bits
- Menyimpan ke `keys/private_key.pem` dan `keys/public_key.pem`

### 2️⃣ **Sign & Verify Pesan**
- Input: Teks pesan
- Output: Signature dalam format Base64
- Setiap operasi tercatat otomatis

### 3️⃣ **Sign & Verify File**
- Upload file untuk ditandatangani
- Verifikasi file dengan signature

### 4️⃣ **Hashing (SHA256/384/512)**
- Hash single message
- Bandingkan 2 message dengan Hamming distance
- Hitung XOR hasil hash

### 5️⃣ **📊 Riwayat Lengkap** ⭐ FITUR BARU
- Lihat semua operasi yang pernah dilakukan
- Filter berdasarkan tipe operasi
- Pagination untuk navigasi
- Akses: `/history`

### 6️⃣ **📈 Statistik Performa** ⭐ FITUR BARU
- Analisis performa per operasi
- Visualisasi dengan chart
- Total, rata-rata, dan distribusi waktu
- Akses: `/statistics`

---

## 🎯 Quick Navigation

| Halaman | URL | Fungsi |
|---------|-----|--------|
| Utama | `http://127.0.0.1:5000/` | Interface utama semua operasi |
| Riwayat | `http://127.0.0.1:5000/history` | Lihat semua riwayat eksekusi |
| Statistik | `http://127.0.0.1:5000/statistics` | Analisis performa sistem |
| History API | `http://127.0.0.1:5000/history-api` | API endpoint riwayat (JSON) |
| Statistics API | `http://127.0.0.1:5000/statistics-api` | API endpoint statistik (JSON) |

---

## 💾 Database

**File:** `history.db` (SQLite)

Otomatis dibuat saat startup. Berisi:
- **history** - Catatan setiap operasi
- **statistics** - Data agregat & performa

---

## 📁 Struktur Project

```
/Users/ratukemala/kriptografi/
├── web_app.py              # Aplikasi Flask utama
├── database.py             # Module database (NEW)
├── requirements.txt        # Dependencies
├── history.db             # Database SQLite (NEW, auto-created)
├── HISTORY_FEATURE.md     # Dokumentasi fitur riwayat (NEW)
├── README_QUICK.md        # File ini
├── keys/                  # Folder untuk DSA keys
│   ├── private_key.pem
│   └── public_key.pem
├── static/
│   └── style.css
└── templates/
    ├── index.html         # Halaman utama
    ├── history.html       # Halaman riwayat (NEW)
    └── statistics.html    # Halaman statistik (NEW)
```

---

## 🔧 Tips & Troubleshooting

### Database auto-initialize
Database akan otomatis dibuat saat aplikasi start. Jika ingin manual:
```bash
python3 -c "from database import init_db; init_db()"
```

### Reset semua data
```bash
rm history.db
python3 -c "from database import init_db; init_db()"
```

### Akses database langsung
```bash
sqlite3 history.db
sqlite> SELECT * FROM history;
sqlite> SELECT * FROM statistics;
```

### View full stats
```python
from database import get_statistics
stats = get_statistics()
for s in stats:
    print(f"{s['operation_name']}: {s['total_executions']} executions")
```

---

## 📝 Contoh Penggunaan

### 1. Generate Keys
1. Buka halaman utama
2. Pilih ukuran kunci (2048 recommended)
3. Klik "Generate Keys"
4. Keys otomatis tersimpan & tercatat di history

### 2. Sign Message
1. Input pesan di form "Sign Pesan"
2. Klik "Sign (Enkripsi)"
3. Copy signature yang ditampilkan
4. Operasi tercatat di database

### 3. Verify Message
1. Paste pesan di form "Verify Pesan"
2. Paste signature yang sudah dicopy
3. Klik "Verify (Dekripsi)"
4. Lihat hasil verifikasi

### 4. Lihat Riwayat
1. Klik tombol "📊 Lihat Riwayat" di halaman utama
2. Lihat tabel semua operasi
3. Filter berdasarkan tipe (sign, verify, hash, dll)
4. Navigasi dengan pagination

### 5. Analisis Statistik
1. Klik tombol "📈 Lihat Statistik"
2. Lihat summary cards (Total, Waktu, Rata-rata)
3. Lihat tabel detail per operasi
4. Analisis chart untuk insight performa

---

## 🔒 Security Notes

- Private key disimpan lokal di `keys/private_key.pem`
- Jangan share file ini dengan siapa pun
- Database berisi metadata, bukan data sensitif lengkap
- Input/output di history dipotong untuk privasi (max 500 char)

---

## ✅ Checklist

- [x] Web interface untuk sign/verify
- [x] Hash dengan SHA256/384/512
- [x] Generate DSA keys (1024/2048/3072)
- [x] File upload support
- [x] Riwayat lengkap semua operasi
- [x] Statistik & visualisasi performa
- [x] Database SQLite otomatis
- [x] API endpoints untuk history & statistics
- [x] Pagination support
- [x] Filter berdasarkan tipe operasi

---

## 📧 Support

Untuk dokumentasi lengkap, baca: `HISTORY_FEATURE.md`

Untuk membuka issue atau pertanyaan, persiapkan:
- Langkah-langkah untuk reproduce
- Screenshot/error message
- Browser & Python version yang digunakan

---

**Happy Crypting! 🚀**
