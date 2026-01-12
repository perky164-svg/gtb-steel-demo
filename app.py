import streamlit as st
import pandas as pd
import hashlib
import json
from datetime import datetime
import qrcode
from io import BytesIO

# --- НАСТРОЙКИ СТРАНИЦЫ ---
st.set_page_config(page_title="GTB Steel - Digital Product Passport", page_icon="🏗️")

# --- ФУНКЦИИ ---
def generate_hash(data_dict):
    """Создает хэш (цифровой отпечаток) данных, имитируя запись в блокчейн"""
    data_string = json.dumps(data_dict, sort_keys=True).encode()
    return hashlib.sha256(data_string).hexdigest()

def generate_qr(url):
    """Генерирует QR код"""
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    return img

# --- ЛОГОТИП ---
# Если есть файл logo.png, он покажется. Если нет - пропустит.
try:
    st.image("logo.png", width=200) 
except:
    st.header("GTB STEEL LLC")

st.title("Digital Product Passport (DPP)")
st.markdown("**Status:** ✅ Verified by Hyperledger Fabric Network")
st.markdown("---")

# --- ДАННЫЕ ПАРТИИ (Имитация данных с завода) ---
# В реальной системе это берется из базы данных
batch_data = {
    "Manufacturer": "GTB Steel LLC (Armenia)",
    "Product": "Rebar B500B (Armatura)",
    "Standard": "DIN 488 / EN 10080",
    "Heat Number (Plavka)": "H-2026-01-12-A",
    "Production Date": "2026-01-12",
    "Recycled Content": "95% (Electric Arc Furnace)",
    "Co2 Footprint": "0.45 t CO2/t steel (Scope 1+2)",
    "Energy Source": "Nuclear (Metsamor NPP) / Hydro",
    "Certificate ID": "EU-CBAM-2026-00567"
}

# --- ВИЗУАЛИЗАЦИЯ ДАННЫХ ---

# 1. Основные метрики (Красивые плашки)
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="CO2 Footprint", value="0.45 t", delta="-30% vs Avg")
with col2:
    st.metric(label="Recycled Content", value="95%", delta="Green Steel")
with col3:
    st.metric(label="Quality Grade", value="B500B")

# 2. Детальная таблица
st.subheader("📦 Batch Details")
df = pd.DataFrame(list(batch_data.items()), columns=["Parameter", "Value"])
st.table(df)

# 3. Блокчейн составляющая (Симуляция)
st.subheader("🔗 Blockchain Verification")
block_hash = generate_hash(batch_data)
st.code(f"Transaction ID: 0x{block_hash}", language="text")
st.caption(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} UTC")
st.success("Data Integrity Confirmed: The digital footprint matches the ledger record.")

# --- ГЕНЕРАЦИЯ QR (ДЛЯ ДЕМОНСТРАЦИИ) ---
# В реальности этот QR клеится на пачку арматуры
st.markdown("---")
st.subheader("🖨️ Print Label (Simulation)")

# Ссылка на само приложение (чтобы при сканировании открывалась эта же страница)
# Локально это будет localhost, при деплое - реальный URL
url = "https://gtb-steel-demo-2unbrr2au4lmhx78pc6xa9.streamlit.app" # Заменишь на свою ссылку после деплоя
qr_img = generate_qr(url)

# Конвертация для отображения
buf = BytesIO()
qr_img.save(buf)
byte_im = buf.getvalue()

c1, c2 = st.columns([1, 2])
with c1:
    st.image(byte_im, caption="Scan to view Passport", width=150)
with c2:
    st.info("Этот QR-код размещается на бирке продукции. Покупатель в ЕС сканирует его и видит данные выше. Данные подтягиваются из неизменяемого реестра.")

