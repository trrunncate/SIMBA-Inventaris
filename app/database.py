import sqlite3
def connect(path):
 c=sqlite3.connect(path); c.row_factory=sqlite3.Row; c.execute("PRAGMA foreign_keys=ON"); return c
def init_db(path):
 c=connect(path)
 c.executescript("""
 CREATE TABLE IF NOT EXISTS barang(id INTEGER PRIMARY KEY AUTOINCREMENT,kode TEXT UNIQUE NOT NULL,nama TEXT NOT NULL,kategori TEXT NOT NULL,lokasi TEXT NOT NULL,jumlah INTEGER NOT NULL CHECK(jumlah>=0),stok_minimum INTEGER NOT NULL CHECK(stok_minimum>=0),kondisi TEXT NOT NULL,jenis TEXT NOT NULL,spesifikasi TEXT DEFAULT '',created_at TEXT DEFAULT CURRENT_TIMESTAMP);
 CREATE TABLE IF NOT EXISTS transaksi(id INTEGER PRIMARY KEY AUTOINCREMENT,barang_id INTEGER NOT NULL,jenis TEXT NOT NULL CHECK(jenis IN ('Masuk','Keluar')),jumlah INTEGER NOT NULL CHECK(jumlah>0),keterangan TEXT DEFAULT '',tanggal TEXT DEFAULT CURRENT_TIMESTAMP,FOREIGN KEY(barang_id) REFERENCES barang(id));
 """); c.commit(); c.close()
