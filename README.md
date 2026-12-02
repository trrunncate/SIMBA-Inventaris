# SIMBA — Sistem Informasi Manajemen Barang (Inventaris)

Aplikasi inventaris berbahasa Indonesia untuk mengelola data barang, memantau stok, serta mencatat barang masuk dan keluar.

## Identitas
- Nama: Berliana Qusnul Martines
- NIM: 2371020062
- Kelas: 7D
- Repository GitHub: https://github.com/trrunncate/SIMBA-Inventaris
- Video Google Drive: (https://drive.google.com/drive/folders/1xsHbFkTlJdVBi5Iz5e6KQjkaXx33rVHj?usp=sharing)

## Fitur
Dashboard, CRUD barang, pencarian, kategori/lokasi/kondisi, stok minimum, transaksi masuk-keluar, riwayat transaksi, dan penyimpanan SQLite.

## Teknologi
Python 3.12, Flask, SQLite, HTML, CSS, JavaScript Fetch API, REST JSON, Docker.

## Struktur
`app/` berisi model, database, repository, API, template, dan aset web. `tests/` berisi pengujian otomatis. `Dockerfile` dan `docker-compose.yml` untuk container.

## Menjalankan lokal (Windows)
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run.py
```
Buka http://localhost:5000

## API
| Metode | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/ringkasan` | Ringkasan dashboard |
| GET | `/api/barang` | Daftar barang |
| GET | `/api/barang?cari=laptop` | Pencarian |
| POST | `/api/barang` | Tambah barang |
| GET | `/api/barang/1` | Detail barang |
| PUT | `/api/barang/1` | Ubah barang |
| DELETE | `/api/barang/1` | Hapus barang |
| POST | `/api/transaksi` | Transaksi stok |
| GET | `/api/transaksi` | Riwayat transaksi |

Contoh JSON POST `/api/barang`:
```json
{"kode":"BRG-001","nama":"Laptop","kategori":"Elektronik","lokasi":"Ruang TU","jumlah":5,"stok_minimum":1,"kondisi":"Baik","jenis":"Elektronik","spesifikasi":"RAM 8 GB"}
```
Contoh JSON POST `/api/transaksi`:
```json
{"barang_id":1,"jenis":"Keluar","jumlah":2,"keterangan":"Dipindahkan ke ruang rapat"}
```

## Penerapan materi
- Variabel dan tipe data: string, integer, dictionary, list.
- Operator: tambah/kurang stok, perbandingan stok minimum, operator logika validasi.
- Percabangan: validasi dan keputusan barang masuk/keluar.
- Perulangan: validasi field dan rendering daftar data.
- Function/method: fungsi validasi, normalisasi, repository, endpoint, dan JavaScript.
- Struktur data: list untuk kumpulan data dan dictionary untuk JSON.
- Encapsulation: atribut model `Barang` disimpan sebagai atribut internal `_kode`, `_nama`, `_jumlah` dan diakses melalui property.
- Inheritance: `BarangElektronik` dan `BarangUmum` mewarisi `Barang`.

## Error handling
400 input salah/stok tidak cukup; 404 data atau endpoint tidak ditemukan; 405 metode tidak didukung; 409 kode duplikat atau barang punya riwayat; 500 kesalahan server. Backend memakai validasi, try/except, rollback transaksi database, dan JSON error response.

## Pengujian
```bash
python -m unittest discover -s tests -v
```
Pengujian mencakup create, nama kosong, kode duplikat, stok keluar, stok tidak cukup, dan ID tidak ditemukan.

## Docker
```bash
docker build -t simba-inventaris .
docker run --name simba-inventaris -p 5000:5000 -v simba_data:/app/data simba-inventaris
```
Atau:
```bash
docker compose up --build
```
Akses http://localhost:5000. Database disimpan pada volume agar persisten.

## Rencana commit bertahap
1. `chore: membuat struktur awal proyek SIMBA`
2. `feat: membuat database dan model barang`
3. `feat: menambahkan repository inventaris`
4. `feat: membuat REST API dan validasi`
5. `feat: membuat antarmuka web SIMBA`
6. `test: menambahkan pengujian API`
7. `build: menambahkan Docker dan Compose`
8. `docs: melengkapi README`

