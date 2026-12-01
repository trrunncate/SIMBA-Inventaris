class Barang:
 def __init__(self,kode,nama,kategori,lokasi,jumlah=0,stok_minimum=1,kondisi="Baik",jenis="Umum",spesifikasi=""):
  self._kode=kode.strip(); self._nama=nama.strip(); self._kategori=kategori.strip(); self._lokasi=lokasi.strip(); self._jumlah=int(jumlah); self._stok_minimum=int(stok_minimum); self._kondisi=kondisi; self._jenis=jenis; self._spesifikasi=spesifikasi
 @property
 def kode(self): return self._kode
 @property
 def nama(self): return self._nama
 @property
 def jumlah(self): return self._jumlah
 def status_stok(self): return "Menipis" if self.jumlah<=self._stok_minimum else "Aman"
 def to_dict(self): return vars(self)|{"status_stok":self.status_stok()}
class BarangElektronik(Barang):
 def __init__(self,*a,**kw): kw["jenis"]="Elektronik"; super().__init__(*a,**kw)
class BarangUmum(Barang):
 def __init__(self,*a,**kw): kw["jenis"]="Umum"; super().__init__(*a,**kw)
