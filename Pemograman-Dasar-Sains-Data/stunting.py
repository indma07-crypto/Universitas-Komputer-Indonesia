from pathlib import Path
import pandas as pd
from openpyxl import load_workbook

# 1. Baca dataset dari Drive E folder Dataset
FOLDER_PATH = Path(r"D:\==Data Mahasiswa==\10125288\Pemograman-Dasar-Sains-Data")
FILE_PATH = FOLDER_PATH / "data_stunting.xlsx"  # sesuaikan nama/ekstensi jika berbeda

if not FILE_PATH.exists():
  raise FileNotFoundError(
      f"File tidak ditemukan di {FILE_PATH}. "
      "Pastikan nama file dan ekstensinya di folder E:\\Dataset sudah sesuai."
  )

# Membaca Excel langsung lewat openpyxl agar melewati cek versi Pandas
wb = load_workbook(filename=str(FILE_PATH), data_only=True, read_only=True)
ws = wb["Sheet1"]

data = list(ws.values)
wb.close()

# Baris pertama dijadikan nama kolom (header), sisanya data
columns = data[0]
rows = data[1:]
df = pd.DataFrame(rows, columns=columns)
print(df.head())  # Menampilkan 5 baris pertama untuk verifikasi