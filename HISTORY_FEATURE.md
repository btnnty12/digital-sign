# 📊 Fitur Riwayat dan Database - Dokumentasi

## Ringkasan

Sistem DSA telah diupgrade dengan fitur **riwayat lengkap dan database** yang melacak setiap operasi yang dilakukan. Semua eksekusi dicatat secara otomatis dengan detail lengkap termasuk waktu, input, output, dan status.

---

## 📁 File-file Baru

### 1. **database.py** (Module Database)
Module utama yang mengelola semua operasi database SQLite.

**Fitur:**
- Inisialisasi database otomatis
- Mencatat setiap operasi ke tabel `history`
- Tracking statistik di tabel `statistics`
- Pagination support
- Filter berdasarkan tipe operasi
- Export data ke CSV

**Fungsi Utama:**
```python
init_db()                           # Inisialisasi database
add_history(...)                    # Tambah record history
get_all_history(limit, offset)      # Ambil semua history dengan pagination
get_history_by_type(type, limit)    # Filter history berdasarkan tipe
get_statistics()                    # Ambil statistik agregat
get_history_count()                 # Hitung total records
get_history_by_date(start, end)     # Filter berdasarkan tanggal
clear_history(keep_days)            # Hapus history lama
export_history_csv(filename)        # Export ke CSV
```

### 2. **history.html** (Halaman Riwayat)
Menampilkan semua riwayat eksekusi dengan:
- Tabel lengkap dengan sortable columns
- Pagination (20 item per halaman)
- Filter berdasarkan tipe operasi
- Timestamp setiap operasi
- Status operasi (success/error/warning)
- Pesan error jika ada

**Akses:** `http://127.0.0.1:5000/history`

### 3. **statistics.html** (Halaman Statistik)
Menampilkan analisis performa operasi dengan:
- Summary cards (Total, Waktu, Rata-rata, Tipe Operasi)
- Tabel statistik detail per operasi
- Visualisasi dengan Chart.js (Bar & Line charts)
- Progress bar proporsi penggunaan
- Tips dan penjelasan

**Akses:** `http://127.0.0.1:5000/statistics`

### 4. **history.db** (Database SQLite)
File database yang berisi:
- **Tabel `history`:** Catatan setiap operasi
  - id, timestamp, operation_type, operation_name
  - input_data, output_data, execution_time_ms
  - status, error_message, additional_info

- **Tabel `statistics`:** Agregat data
  - operation_type, operation_name
  - total_executions, total_time_ms
  - last_execution

---

## 🔄 Integrasi dengan web_app.py

Setiap route telah diupdate untuk mencatat otomatis:

### Generate Keys
```
Operation Type: key-gen
Input: key_size=2048
Output: paths kunci yang dibuat
```

### Sign Message/File
```
Operation Type: sign
Input: nama file atau text (max 100 char)
Output: signature preview (max 100 char)
Additional: signature size, file size
```

### Verify Message/File
```
Operation Type: verify
Input: nama file atau text (max 100 char)
Output: valid=true/false
Additional: decode mode (base64/raw)
```

### Hash Message
```
Operation Type: hash
Input: message (max 100 char)
Output: hamming distance (jika compare)
Additional: algorithm, percent diff
```

---

## 📊 API Endpoints

### History API
```
GET /history-api?page=1&type=sign&per_page=20

Response:
{
  "success": true,
  "data": [...],
  "pagination": {
    "page": 1,
    "per_page": 20,
    "total": 100,
    "total_pages": 5
  }
}
```

### Statistics API
```
GET /statistics-api

Response:
{
  "success": true,
  "data": [
    {
      "operation_type": "sign",
      "operation_name": "Sign Message",
      "total_executions": 45,
      "total_time_ms": 234.567,
      "avg_time_ms": 5.212,
      "last_execution": "2025-12-10T19:23:45"
    },
    ...
  ]
}
```

---

## 🎯 Penggunaan

### 1. Melihat Riwayat Operasi
1. Buka halaman utama: `http://127.0.0.1:5000`
2. Klik tombol **"📊 Lihat Riwayat"**
3. Lihat tabel lengkap semua operasi
4. Gunakan tombol filter untuk melihat operasi tertentu
5. Gunakan pagination untuk melihat halaman lain

### 2. Melihat Statistik
1. Dari halaman utama, klik **"📈 Lihat Statistik"**
2. Lihat ringkasan keseluruhan (Total, Waktu, Rata-rata)
3. Lihat tabel detail per operasi
4. Analisis chart visualisasi performa

### 3. Mengakses Data via API
```bash
# Ambil history page 1
curl "http://127.0.0.1:5000/history-api?page=1"

# Filter hanya operasi sign
curl "http://127.0.0.1:5000/history-api?type=sign"

# Ambil statistik
curl "http://127.0.0.1:5000/statistics-api"
```

---

## 💾 Database Schema

### Tabel: history
| Kolom | Tipe | Deskripsi |
|-------|------|-----------|
| id | INTEGER | Primary key, auto-increment |
| timestamp | TEXT | ISO format timestamp |
| operation_type | TEXT | Tipe operasi (key-gen, sign, verify, hash) |
| operation_name | TEXT | Nama operasi deskriptif |
| input_data | TEXT | Data input (max 500 char preview) |
| output_data | TEXT | Data output (max 500 char preview) |
| execution_time_ms | REAL | Waktu eksekusi dalam millisecond |
| status | TEXT | success, error, atau warning |
| error_message | TEXT | Pesan error jika ada |
| additional_info | TEXT | Info tambahan (JSON atau text) |

### Tabel: statistics
| Kolom | Tipe | Deskripsi |
|-------|------|-----------|
| id | INTEGER | Primary key |
| operation_type | TEXT | Tipe operasi |
| operation_name | TEXT | Nama operasi |
| total_executions | INTEGER | Jumlah eksekusi |
| total_time_ms | REAL | Total waktu |
| last_execution | TEXT | Timestamp eksekusi terakhir |

---

## 🧹 Maintenance

### Hapus History Lama (> 30 hari)
```python
from database import clear_history
clear_history(keep_days=30)
```

### Hapus Semua History
```python
from database import clear_history
clear_history()  # Hapus semua
```

### Export History ke CSV
```python
from database import export_history_csv
export_history_csv("/path/to/export.csv")
```

---

## 📈 Contoh Insights dari Statistik

1. **Performance Optimization:** 
   - Lihat operasi mana yang paling lambat
   - Rata-rata waktu per operasi
   - Trend performa dari waktu ke waktu

2. **Usage Analytics:**
   - Operasi mana yang paling sering digunakan
   - Proporsi penggunaan setiap fitur
   - Waktu sibuk (peak usage)

3. **Error Tracking:**
   - Berapa banyak error per tipe operasi
   - Pesan error apa yang paling umum
   - Status operasi (success vs failure rate)

---

## 🔐 Keamanan & Privasi

- ✅ Data tersimpan lokal di SQLite
- ✅ Tidak ada data sensitif (hanya preview/metadata)
- ✅ Full data dapat dihapus kapan saja
- ✅ Input/output dipotong untuk preview (max 500 char)

---

## 🚀 Fitur Mendatang (Potensial)

- [ ] Export history ke format lain (JSON, XML)
- [ ] Schedule clear history otomatis
- [ ] Dashboard dengan real-time monitoring
- [ ] Comparison mode untuk analisis performa
- [ ] Alert system untuk error atau anomali
- [ ] Data backup otomatis

---

## 📞 Troubleshooting

**Q: Database tidak ditemukan saat startup?**
A: Database akan auto-create saat `init_db()` dipanggil. Jika tidak ada, jalankan:
```bash
python3 -c "from database import init_db; init_db()"
```

**Q: Riwayat terlalu banyak dan membuat database membesar?**
A: Hapus history lama dengan `clear_history(keep_days=30)` atau gunakan export + delete.

**Q: Bagaimana cara reset/clear semua data?**
A: 
```bash
rm /Users/ratukemala/kriptografi/history.db
python3 -c "from database import init_db; init_db()"
```

---

## 📝 Catatan

- Setiap operasi otomatis tercatat tanpa perlu konfigurasi tambahan
- Data history bersifat read-only dari UI (tidak bisa edit)
- Statistik dihitung real-time dari tabel history
- Timestamp menggunakan ISO format untuk consistency
- Execution time akurat hingga millisecond (ms)

**Selamat menggunakan fitur riwayat baru! 🎉**
