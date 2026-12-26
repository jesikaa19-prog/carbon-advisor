[personal_carbon_footprint_advisor_readme.md](https://github.com/user-attachments/files/36860219/personal_carbon_footprint_advisor_readme.md)
# 🌱 Personal Carbon Footprint Advisor

Aplikasi web interaktif berbasis **Artificial Intelligence (Multi-Layer Perceptron / MLP)** dan **Streamlit** untuk memperkirakan jejak karbon bulanan individu berdasarkan **19 parameter gaya hidup**, menampilkan visualisasi status emisi menggunakan *gauge chart*, serta memberikan rekomendasi aksi ramah lingkungan secara *real-time*.

Proyek ini disusun untuk memenuhi **penilaian UAS** sekaligus kategori **Artificial Intelligence (AI) & Software Development** pada kompetisi **IGNITION 2026** (sebelumnya Gelar Karya Mahasiswa / GKM).

---

## ✨ Fitur Utama
- **Form Input 19 Parameter (4 Tab):** Terdiri dari *Profil*, *Transportasi*, *Energi*, dan *Konsumsi* (termasuk *multiselect* untuk alat memasak dan jenis sampah yang didaur ulang).
- **Prediksi Regresi Berbasis MLP:** Memperkirakan total emisi karbon bulanan (dalam `kg CO₂/bln`) menggunakan model *deep learning* yang telah dilatih pada dataset *Individual Carbon Footprint Calculation*.
- **Simulasi "What-If" Real-Time:** Mengubah pilihan atau menggeser *slider* langsung memperbarui hasil prediksi tanpa perlu memuat ulang halaman.
- **Visualisasi Gauge Chart:** Mengelompokkan hasil ke dalam kategori *Rendah*, *Sedang*, dan *Tinggi* menggunakan Plotly.
- **Rekomendasi Personal:** Memberikan saran pengurangan emisi dinamis berdasarkan kebiasaan input pengguna.

---

## 🧠 Metodologi & Evaluasi Model
1. **Preprocessing:**
   - Mengisi nilai kosong pada `Vehicle Type` dengan `'none'` untuk pengguna transportasi publik atau non-kendaraan pribadi.
   - Mengekstrak kolom daftar (`Recycling` dan `Cooking_With`) menjadi fitur biner (`0`/`1`).
   - Menerapkan `StandardScaler` pada fitur numerik dan `OneHotEncoder` pada fitur kategorikal melalui `ColumnTransformer`.
2. **Arsitektur MLP:**
   - *Input Layer* → `Dense(128, relu)` → `Dropout(0.2)` → `Dense(64, relu)` → `Dropout(0.1)` → `Dense(32, relu)` → `Dense(1, linear)`.
   - Optimizer: `Adam`, Loss: `MSE`, dilengkapi `EarlyStopping`.
3. **Ringkasan Evaluasi (Test Set):**
   - **MAE:** `76.88 kg CO₂`
   - **RMSE:** `106.65 kg CO₂`
   - **R² Score:** `0.9891`

---

## 📁 Struktur Repositori
```text
carbon-advisor/
├── app.py               # Aplikasi web Streamlit
├── model_mlp.keras      # Model MLP hasil pelatihan di Google Colab
├── preprocessor.pkl     # Pipeline preprocessing (scaler & encoder)
├── requirements.txt     # Daftar dependensi Python
└── README.md            # Dokumentasi proyek
```

---

## 🚀 Menjalankan Secara Lokal
1. Clone repositori ini atau unduh seluruh file ke satu folder:
   ```bash
   git clone https://github.com/jesikaa19-prog/carbon-advisor.git
   cd carbon-advisor
   ```
2. Install dependensi:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan aplikasi Streamlit:
   ```bash
   streamlit run app.py
   ```

---

## 🌐 Deployment
Aplikasi ini dapat di-*deploy* ke **Streamlit Community Cloud** dengan konfigurasi:
- **Repository:** `jesikaa19-prog/carbon-advisor`
- **Branch:** `main`
- **Main file path:** `app.py`
- **Python version:** `3.11` (disarankan untuk kompatibilitas TensorFlow/Keras)

---

## 📊 Sumber Dataset
- **Individual Carbon Footprint Calculation** (Kaggle) — fitur input gaya hidup dan target `CarbonEmission`.
