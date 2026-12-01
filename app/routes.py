import sqlite3
from flask import Blueprint,current_app,jsonify,request
from .repository import Inventaris
api=Blueprint("api",__name__)
def r(): return Inventaris(current_app.config["DATABASE"])
def err(msg,code): return jsonify({"berhasil":False,"pesan":msg}),code
def valid(d):
 if not isinstance(d,dict): return "Kirim data dalam format JSON object"
 for k in ("kode","nama","kategori","lokasi"):
  if not isinstance(d.get(k),str) or not d[k].strip(): return f"{k} wajib diisi"
 try: n=int(d.get("jumlah",0)); m=int(d.get("stok_minimum",1))
 except (ValueError,TypeError): return "Jumlah dan stok minimum harus berupa angka bulat"
 if n<0 or m<0: return "Stok tidak boleh negatif"
 if d.get("kondisi","Baik") not in ["Baik","Rusak Ringan","Rusak Berat"]: return "Kondisi tidak valid"
 if d.get("jenis","Umum") not in ["Umum","Elektronik"]: return "Jenis tidak valid"
 return None
def clean(d): return {"kode":d["kode"].strip(),"nama":d["nama"].strip(),"kategori":d["kategori"].strip(),"lokasi":d["lokasi"].strip(),"jumlah":int(d.get("jumlah",0)),"stok_minimum":int(d.get("stok_minimum",1)),"kondisi":d.get("kondisi","Baik"),"jenis":d.get("jenis","Umum"),"spesifikasi":str(d.get("spesifikasi",""))}
@api.get("/ringkasan")
def summary(): return jsonify({"berhasil":True,"data":r().summary()}),200
@api.get("/barang")
def all_items():
 d=r().all(request.args.get("cari","").strip()); return jsonify({"berhasil":True,"jumlah_data":len(d),"data":d}),200
@api.post("/barang")
def add():
 try:
  d=request.get_json(silent=True); e=valid(d)
  if e:return err(e,400)
  return jsonify({"berhasil":True,"pesan":"Barang berhasil ditambahkan","data":r().add(clean(d))}),201
 except sqlite3.IntegrityError:return err("Kode barang sudah digunakan",409)
 except Exception: current_app.logger.exception("Tambah barang gagal"); return err("Kesalahan internal server",500)
@api.get("/barang/<int:i>")
def one(i):
 d=r().one(i); return (jsonify({"berhasil":True,"data":d}),200) if d else err("Barang tidak ditemukan",404)
@api.put("/barang/<int:i>")
def update(i):
 try:
  if not r().one(i):return err("Barang tidak ditemukan",404)
  d=request.get_json(silent=True); e=valid(d)
  if e:return err(e,400)
  r().update(i,clean(d)); return jsonify({"berhasil":True,"pesan":"Data barang diperbarui"}),200
 except sqlite3.IntegrityError:return err("Kode barang sudah digunakan",409)
 except Exception:current_app.logger.exception("Ubah barang gagal");return err("Kesalahan internal server",500)
@api.delete("/barang/<int:i>")
def delete(i):
 x=r().delete(i)
 if x=="riwayat":return err("Barang memiliki riwayat transaksi dan tidak dapat dihapus",409)
 if not x:return err("Barang tidak ditemukan",404)
 return jsonify({"berhasil":True,"pesan":"Barang dihapus"}),200
@api.post("/transaksi")
def tx():
 try:
  d=request.get_json(silent=True)
  if not isinstance(d,dict):return err("Data harus berupa JSON object",400)
  try:i=int(d.get("barang_id")); n=int(d.get("jumlah"))
  except (ValueError,TypeError):return err("ID barang dan jumlah harus angka",400)
  if d.get("jenis") not in ["Masuk","Keluar"]:return err("Jenis transaksi harus Masuk atau Keluar",400)
  if n<=0:return err("Jumlah harus lebih dari nol",400)
  x=r().transaction(i,d["jenis"],str(d.get("keterangan","")),n)
  if "error" in x:return err(x["error"],x["code"])
  return jsonify({"berhasil":True,"pesan":"Transaksi dicatat","data":x}),201
 except Exception:current_app.logger.exception("Transaksi gagal");return err("Kesalahan internal server",500)
@api.get("/transaksi")
def transactions():return jsonify({"berhasil":True,"data":r().transactions()}),200
@api.errorhandler(404)
def not_found(e):return err("Alamat API tidak ditemukan",404)
@api.errorhandler(405)
def method(e):return err("Metode HTTP tidak diizinkan",405)
