from .database import connect
class Inventaris:
 def __init__(self,path): self.path=path
 def all(self,q=""):
  c=connect(self.path); rows=c.execute("SELECT * FROM barang WHERE kode LIKE ? OR nama LIKE ? OR kategori LIKE ? OR lokasi LIKE ? ORDER BY id DESC",(f"%{q}%",)*4).fetchall(); c.close(); return [dict(x) for x in rows]
 def one(self,i):
  c=connect(self.path); x=c.execute("SELECT * FROM barang WHERE id=?",(i,)).fetchone(); c.close(); return dict(x) if x else None
 def add(self,d):
  c=connect(self.path); cur=c.execute("INSERT INTO barang(kode,nama,kategori,lokasi,jumlah,stok_minimum,kondisi,jenis,spesifikasi) VALUES(?,?,?,?,?,?,?,?,?)",tuple(d[k] for k in ("kode","nama","kategori","lokasi","jumlah","stok_minimum","kondisi","jenis","spesifikasi"))); c.commit(); i=cur.lastrowid; c.close(); return self.one(i)
 def update(self,i,d):
  c=connect(self.path); cur=c.execute("UPDATE barang SET kode=?,nama=?,kategori=?,lokasi=?,jumlah=?,stok_minimum=?,kondisi=?,jenis=?,spesifikasi=? WHERE id=?",tuple(d[k] for k in ("kode","nama","kategori","lokasi","jumlah","stok_minimum","kondisi","jenis","spesifikasi"))+(i,)); c.commit(); ok=cur.rowcount>0; c.close(); return ok
 def delete(self,i):
  c=connect(self.path); n=c.execute("SELECT COUNT(*) FROM transaksi WHERE barang_id=?",(i,)).fetchone()[0]
  if n: c.close(); return "riwayat"
  cur=c.execute("DELETE FROM barang WHERE id=?",(i,)); c.commit(); ok=cur.rowcount>0; c.close(); return ok
 def transaction(self,i,kind,note,qty):
  c=connect(self.path)
  try:
   c.execute("BEGIN"); row=c.execute("SELECT jumlah FROM barang WHERE id=?",(i,)).fetchone()
   if not row: c.rollback(); return {"error":"Barang tidak ditemukan","code":404}
   if kind=="Keluar" and qty>row["jumlah"]: c.rollback(); return {"error":"Stok tidak mencukupi","code":400}
   stock=row["jumlah"]+qty if kind=="Masuk" else row["jumlah"]-qty
   c.execute("UPDATE barang SET jumlah=? WHERE id=?",(stock,i)); cur=c.execute("INSERT INTO transaksi(barang_id,jenis,jumlah,keterangan) VALUES(?,?,?,?)",(i,kind,qty,note)); c.commit(); return {"id":cur.lastrowid,"stok_baru":stock}
  except: c.rollback(); raise
  finally: c.close()
 def transactions(self):
  c=connect(self.path); rows=c.execute("SELECT t.*,b.kode,b.nama FROM transaksi t JOIN barang b ON b.id=t.barang_id ORDER BY t.id DESC LIMIT 100").fetchall(); c.close(); return [dict(x) for x in rows]
 def summary(self):
  c=connect(self.path); d={"total_jenis_barang":c.execute("SELECT COUNT(*) FROM barang").fetchone()[0],"total_unit":c.execute("SELECT COALESCE(SUM(jumlah),0) FROM barang").fetchone()[0],"stok_menipis":c.execute("SELECT COUNT(*) FROM barang WHERE jumlah<=stok_minimum").fetchone()[0],"barang_masuk":c.execute("SELECT COALESCE(SUM(jumlah),0) FROM transaksi WHERE jenis='Masuk'").fetchone()[0]}; c.close(); return d
