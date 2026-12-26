import streamlit as st
import pandas as pd
import joblib
import tensorflow as tf
import plotly.graph_objects as go

# Konfigurasi Halaman
st.set_page_config(
    page_title="Personal Carbon Footprint Advisor",
    page_icon="🌱",
    layout="wide"
)

@st.cache_resource
def load_assets():
    model = tf.keras.models.load_model('model_mlp.keras')
    preprocessor = joblib.load('preprocessor.pkl')
    return model, preprocessor

model, preprocessor = load_assets()

st.title("🌱 Personal Carbon Footprint Advisor")
st.markdown(
    "Prediksi jejak karbon bulanan Anda berbasis **Multi-Layer Perceptron (MLP)** "
    "dari 19 parameter gaya hidup untuk mendukung inovasi hijau dan berkelanjutan."
)
st.divider()

col1, col2 = st.columns([1.1, 1], gap="large")

with col1:
    st.subheader("📋 Input Gaya Hidup (19 Parameter)")
    tab1, tab2, tab3, tab4 = st.tabs(["👤 Profil", "🚗 Transportasi", "⚡ Energi", "♻️ Konsumsi"])

    with tab1:
        body_type = st.selectbox("Body Type", ["underweight", "normal", "overweight", "obese"], index=1)
        sex = st.selectbox("Jenis Kelamin", ["female", "male"])
        diet = st.selectbox("Pola Makan (Diet)", ["omnivore", "pescatarian", "vegetarian", "vegan"])
        shower = st.selectbox("Frekuensi Mandi", ["daily", "twice a day", "more frequently", "less frequently"])
        social = st.selectbox("Aktivitas Sosial", ["never", "sometimes", "often"], index=1)

    with tab2:
        transport = st.selectbox("Transportasi Utama", ["public", "walk/bicycle", "private"])
        if transport == "private":
            vehicle_type = st.selectbox("Jenis Bahan Bakar Kendaraan", ["petrol", "diesel", "hybrid", "lpg", "electric"])
        else:
            vehicle_type = "none"
            st.info("Jenis kendaraan otomatis diset ke 'none' karena tidak menggunakan kendaraan pribadi.")
        vehicle_dist = st.slider("Jarak Tempuh Kendaraan per Bulan (km)", 0, 10000, 500, step=50)
        air_travel = st.selectbox("Frekuensi Perjalanan Pesawat", ["never", "rarely", "frequently", "very frequently"], index=1)

    with tab3:
        heating = st.selectbox("Sumber Energi Pemanas/Rumah", ["electricity", "natural gas", "wood", "coal"])
        energy_eff = st.selectbox("Menggunakan Perangkat Hemat Energi?", ["Yes", "Sometimes", "No"])
        cooking_selected = st.multiselect(
            "Alat Memasak yang Digunakan",
            ["Stove", "Oven", "Microwave", "Grill", "Airfryer"],
            default=["Stove"]
        )
        tv_pc_hours = st.slider("Durasi TV / PC per Hari (jam)", 0, 24, 6)
        internet_hours = st.slider("Durasi Internet per Hari (jam)", 0, 24, 8)

    with tab4:
        grocery_bill = st.slider("Pengeluaran Belanja Bulanan (USD)", 50, 500, 180, step=10)
        new_clothes = st.slider("Jumlah Baju Baru per Bulan", 0, 50, 5)
        waste_size = st.selectbox("Ukuran Kantong Sampah", ["small", "medium", "large", "extra large"], index=1)
        waste_count = st.slider("Jumlah Kantong Sampah per Minggu", 1, 10, 3)
        recycle_selected = st.multiselect(
            "Jenis Sampah yang Didaur Ulang",
            ["Paper", "Plastic", "Glass", "Metal"],
            default=["Paper", "Plastic"]
        )

# Susun DataFrame Input sesuai urutan & nama kolom saat training
input_dict = {
    'Body Type': body_type,
    'Sex': sex,
    'Diet': diet,
    'How Often Shower': shower,
    'Heating Energy Source': heating,
    'Transport': transport,
    'Vehicle Type': vehicle_type,
    'Social Activity': social,
    'Monthly Grocery Bill': grocery_bill,
    'Frequency of Traveling by Air': air_travel,
    'Vehicle Monthly Distance Km': vehicle_dist,
    'Waste Bag Size': waste_size,
    'Waste Bag Weekly Count': waste_count,
    'How Long TV PC Daily Hour': tv_pc_hours,
    'How Many New Clothes Monthly': new_clothes,
    'How Long Internet Daily Hour': internet_hours,
    'Energy efficiency': energy_eff,
}

# Tambahkan kolom biner untuk Recycling & Cooking_With
for item in ['Paper', 'Plastic', 'Glass', 'Metal']:
    input_dict[f'Recycle_{item}'] = 1 if item in recycle_selected else 0

for item in ['Stove', 'Oven', 'Microwave', 'Grill', 'Airfryer']:
    input_dict[f'Cook_{item}'] = 1 if item in cooking_selected else 0

input_df = pd.DataFrame([input_dict])

# Prediksi
processed_input = preprocessor.transform(input_df)
prediction = max(0.0, float(model.predict(processed_input, verbose=0)[0][0]))

with col2:
    st.subheader("📊 Hasil Prediksi Jejak Karbon")

    if prediction < 1500:
        kategori, warna = "Rendah (Ramah Lingkungan)", "green"
    elif prediction < 3000:
        kategori, warna = "Sedang (Perlu Optimasi)", "orange"
    else:
        kategori, warna = "Tinggi (Perlu Tindakan Segera)", "red"

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=prediction,
        number={'suffix': " kg CO₂/bln", 'font': {'size': 34}},
        title={'text': f"Status: {kategori}", 'font': {'size': 18}},
        gauge={
            'axis': {'range': [0, 6000]},
            'bar': {'color': warna},
            'steps': [
                {'range': [0, 1500], 'color': "#e8f5e9"},
                {'range': [1500, 3000], 'color': "#fff3e0"},
                {'range': [3000, 6000], 'color': "#ffebee"}
            ],
        }
    ))
    fig.update_layout(height=320, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("💡 Rekomendasi Personal")
    saran = []

    if transport == "private" and vehicle_type in ["petrol", "diesel"] and vehicle_dist > 500:
        saran.append("🚗 **Transportasi:** Pertimbangkan beralih ke transportasi umum, *carpooling*, atau kendaraan *hybrid/electric* untuk menekan emisi bahan bakar fosil.")
    if diet == "omnivore":
        saran.append("🥗 **Pola Makan:** Kurangi konsumsi daging merah 1–2 hari per minggu (*Meatless Monday*).")
    if air_travel in ["frequently", "very frequently"]:
        saran.append("✈️ **Perjalanan Udara:** Kurangi penerbangan jarak pendek atau manfaatkan pertemuan daring.")
    if energy_eff == "No":
        saran.append("⚡ **Efisiensi Energi:** Gunakan peralatan elektronik hemat daya dan matikan perangkat saat tidak dipakai.")
    if len(recycle_selected) < 2 or waste_count >= 5:
        saran.append("♻️ **Pengelolaan Sampah:** Tingkatkan pemilahan sampah (kertas, plastik, kaca, logam) dan kurangi plastik sekali pakai.")
    if new_clothes > 10:
        saran.append("👕 **Fast Fashion:** Kurangi pembelian pakaian baru setiap bulan untuk menekan emisi industri tekstil.")

    if not saran:
        st.success("🎉 Gaya hidup Anda sudah sangat ramah lingkungan! Pertahankan kebiasaan baik ini.")
    else:
        for item in saran:
            st.info(item)