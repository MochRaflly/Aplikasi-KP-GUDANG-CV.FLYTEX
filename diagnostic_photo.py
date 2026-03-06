import os
import django
import sys
from django.core.files import File
from pathlib import Path

# ==============================================================================
# BAGIAN 1: KONFIGURASI DAN INISIALISASI DJANGO (SANGAT PENTING!)
# ==============================================================================
# Agar kita bisa mengakses database Django secara mandiri (standalone script), 
# kita perlu memuat setting proyek 'flytex'.
# Bagian ini 'meminjam' mesin Django agar bisa jalan di luar website utama.

print("--- [TAHAP 1] Menyiapkan Lingkungan Django ---")
try:
    # Mengatur variabel lingkungan untuk menunjuk ke settings.py proyek Anda
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'flytex.settings')
    
    # Menjalankan mesin Django
    django.setup()
    print("STATUS: Django berhasil diinisialisasi.\n")
except Exception as e:
    print(f"FATAL ERROR: Gagal memuat Django. Apakah Anda menjalankan ini di folder yang benar? \nDetail: {e}")
    sys.exit(1)

# Import model Product dilakukan SETELAH django.setup()
try:
    from products.models import Product
except ImportError:
    print("ERROR: Model 'Product' tidak ditemukan. Pastikan folder 'products' ada di direktori ini.")
    sys.exit(1)

# ==============================================================================
# BAGIAN 2: LOGIKA PENCARIAN FOTO OTOMATIS (SMART SEARCH)
# ==============================================================================

def cari_produk_dan_perbaiki():
    """
    Fungsi ini akan memindai seluruh produk di database dan mencoba
    mencari file foto yang hilang secara cerdas.
    """
    print("--- [TAHAP 2] Memulai Pemindaian Produk ---")
    
    # Mengambil semua baris data dari tabel Product
    data_produk = Product.objects.all()
    total_produk = data_produk.count()
    
    if total_produk == 0:
        print("INFO: Tidak ada data produk untuk diproses.")
        return

    print(f"LOG: Ditemukan {total_produk} produk di database.\n")

    # Folder tempat menyimpan gambar (biasanya media/products/)
    folder_media = Path('media/products')
    
    # Loop melalui setiap produk satu per satu
    for index, p in enumerate(data_produk, 1):
        print(f"[{index}/{total_produk}] Memeriksa: {p.name}")
        
        # Mengecek apakah field 'photo' di database sudah terisi atau belum
        sudah_ada_foto = bool(p.photo)
        
        if sudah_ada_foto:
            # Jika sudah ada foto, kita cek apakah file fisiknya benar-benar ada di disk
            if p.photo.storage.exists(p.photo.name):
                print(f"   - Hasil: OK (Foto ada: {p.photo.name})")
            else:
                print(f"   - Hasil: PERINGATAN (Link ada di database, tapi file fisik HILANG!)")
                sudah_ada_foto = False # Kita anggap hilang agar bisa diperbaiki di bawah
        
        # Jika foto kosong atau file fisiknya hilang, kita coba cari file cadangan
        if not sudah_ada_foto:
            print("   - Mencoba mencari file cadangan di folder media...")
            
            # Kita coba beberapa kemungkinan nama file agar lebih fleksibel
            target_pencarian = [
                folder_media / '2.png',           # Versi default dari skrip lama
                folder_media / f"{p.id}.png",     # Berdasarkan ID produk (contoh: 1.png)
                folder_media / f"{p.id}.jpeg",    # Berdasarkan ID versi jpeg
                folder_media / "PE_20.jpeg",      # File spesifik yang sering ada di folder Anda
            ]
            
            file_ditemukan = None
            for path_calon in target_pencarian:
                if path_calon.exists():
                    file_ditemukan = path_calon
                    break # Berhenti jika sudah menemukan satu yang cocok
            
            if file_ditemukan:
                print(f"   - SUKSES: Menemukan file cocok di: {file_ditemukan}")
                try:
                    # Membuka file gambar dalam mode Binary ('rb')
                    with open(file_ditemukan, 'rb') as f:
                        # Menyimpan ke database dan memindahkan file ke storage Django
                        p.photo.save(file_ditemukan.name, File(f), save=True)
                    print(f"   - STATUS: Database berhasil diperbarui untuk {p.name}!")
                except Exception as error_simpan:
                    print(f"   - ERROR: Gagal menyimpan ke database. Detail: {error_simpan}")
            else:
                print("   - HASIL: Gagal menemukan file yang cocok. Silakan upload manual.")

    print("\n" + "="*50)
    print("PROSES SELESAI: Semua produk telah diperiksa.")
    print("="*50)

# ==============================================================================
# BAGIAN 3: TITIK MASUK (ENTRY POINT)
# ==============================================================================
# Ini adalah bagian yang akan dijalankan pertama kali saat skrip dipanggil.

if __name__ == "__main__":
    # Menambahkan sedikit jeda visual agar user bisa membaca output
    print("Script Diagnostik Flytex v2.0")
    print("---------------------------------")
    
    # Panggil fungsi utama
    cari_produk_dan_perbaiki()

