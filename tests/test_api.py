import os,tempfile,unittest
from app import create_app
class TestSIMBA(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.client=create_app({"TESTING":True,"DATABASE":os.path.join(self.tmp.name,"t.db")}).test_client()
  self.data={"kode":"BRG-01","nama":"Laptop","kategori":"Elektronik","lokasi":"Ruang TU","jumlah":5,"stok_minimum":1,"kondisi":"Baik","jenis":"Elektronik","spesifikasi":"RAM 8GB"}
 def tearDown(self):self.tmp.cleanup()
 def test_create(self):self.assertEqual(self.client.post("/api/barang",json=self.data).status_code,201)
 def test_empty_name(self):
  d=dict(self.data);d["nama"]="";self.assertEqual(self.client.post("/api/barang",json=d).status_code,400)
 def test_duplicate(self):
  self.client.post("/api/barang",json=self.data);self.assertEqual(self.client.post("/api/barang",json=self.data).status_code,409)
 def test_stock_out(self):
  i=self.client.post("/api/barang",json=self.data).get_json()["data"]["id"]
  self.assertEqual(self.client.post("/api/transaksi",json={"barang_id":i,"jenis":"Keluar","jumlah":2}).status_code,201)
  self.assertEqual(self.client.get(f"/api/barang/{i}").get_json()["data"]["jumlah"],3)
 def test_stock_shortage(self):
  i=self.client.post("/api/barang",json=self.data).get_json()["data"]["id"]
  self.assertEqual(self.client.post("/api/transaksi",json={"barang_id":i,"jenis":"Keluar","jumlah":9}).status_code,400)
 def test_not_found(self):self.assertEqual(self.client.get("/api/barang/999").status_code,404)
if __name__=="__main__":unittest.main()
