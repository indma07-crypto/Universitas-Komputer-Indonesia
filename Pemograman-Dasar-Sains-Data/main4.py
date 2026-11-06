import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

lokasi_folder = os.path.dirname(os.path.abspath(__file__))
lokasi_file = os.path.join(lokasi_folder, "dataset_melon_subang_2026(1).xlsx")

df = pd.read_excel(lokasi_file)
print("Dataset berhasil dimuat!")
print(f"Jumlah data: {len(df)} baris\n")

X = df.drop(columns=["ID_Sampel", "Tanggal", "Volume_Irigasi_Aktual_mm"])
y = df["Volume_Irigasi_Aktual_mm"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = LinearRegression()
model.fit(X_train_scaled, y_train)

def prediksi_volume_irigasi(suhu, kelembaban, curah_hujan, evapotranspirasi):
    input_data = pd.DataFrame([{
        "Suhu_Udara_C": suhu,
        "Kelembaban_Tanah_Pct": kelembaban,
        "Curah_Hujan_mm": curah_hujan,
        "Evapotranspirasi_Aktual_mm": evapotranspirasi,
    }])
    
    input_scaled = scaler.transform(input_data)
    
    estimasi = model.predict(input_scaled)[0]
    return round(max(0, estimasi), 2)

suhu_test = 29.0
kelembaban_test = 68.4
curah_hujan_test = 0.0
evapo_test = 3.6

hasil = prediksi_volume_irigasi(suhu_test, kelembaban_test, curah_hujan_test, evapo_test)
print("=== HASIL PREDIKSI ===")
print(f"Estimasi Volume Irigasi yang dibutuhkan: {hasil} mm\n")

# --- VISUALISASI DATA (3 Grafik dalam 1 Jendela) ---
sns.set(style="whitegrid")
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Grafik 1: Pengaruh Suhu Udara
sns.regplot(data=df, x="Suhu_Udara_C", y="Volume_Irigasi_Aktual_mm", color="orange", scatter_kws={'alpha':0.6}, ax=axes[0])
axes[0].set_title("Pengaruh Suhu Udara thd Irigasi", fontweight="bold")
axes[0].set_xlabel("Suhu Udara (°C)")
axes[0].set_ylabel("Volume Irigasi (mm)")

# Grafik 2: Pengaruh Evapotranspirasi
sns.regplot(data=df, x="Evapotranspirasi_Aktual_mm", y="Volume_Irigasi_Aktual_mm", color="green", scatter_kws={'alpha':0.6}, ax=axes[1])
axes[1].set_title("Pengaruh Evapotranspirasi thd Irigasi", fontweight="bold")
axes[1].set_xlabel("Evapotranspirasi Aktual (mm)")
axes[1].set_ylabel("Volume Irigasi (mm)")

# Grafik 3: Distribusi Kebutuhan Irigasi
sns.histplot(df["Volume_Irigasi_Aktual_mm"], kde=True, color="blue", bins=15, ax=axes[2])
axes[2].set_title("Distribusi Volume Irigasi Aktual", fontweight="bold")
axes[2].set_xlabel("Volume Irigasi (mm)")
axes[2].set_ylabel("Frekuensi")

plt.tight_layout()
plt.show()