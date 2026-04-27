from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "agro_productivity_model.joblib"


st.set_page_config(page_title="Agro ML IA", page_icon="🌱", layout="wide")

st.title("Agro ML IA")
st.caption("Previsao de produtividade agricola com machine learning.")

if not MODEL_PATH.exists():
    st.warning(
        "Modelo ainda nao encontrado. Rode `src/generate_dataset.py` e depois `src/train_model.py`."
    )
    st.stop()

model = joblib.load(MODEL_PATH)

regions = ["Centro-Oeste", "Sudeste", "Sul", "Nordeste", "Norte"]

left, right = st.columns(2)

with left:
    region = st.selectbox("Regiao", regions)
    rainfall_mm = st.slider("Chuva acumulada (mm)", 200, 1800, 950)
    avg_temp_c = st.slider("Temperatura media (C)", 12.0, 38.0, 25.0, 0.1)
    soil_ph = st.slider("pH do solo", 4.0, 8.0, 6.1, 0.1)
    nitrogen_kg_ha = st.slider("Nitrogenio (kg/ha)", 20, 260, 140)

with right:
    pest_index = st.slider("Indice de pragas", 0.0, 10.0, 3.0, 0.1)
    irrigation = st.selectbox("Irrigacao", ["nao", "sim"])
    seed_quality = st.slider("Qualidade da semente", 50, 100, 82)
    organic_matter_pct = st.slider("Materia organica (%)", 1.0, 8.0, 3.5, 0.1)
    plant_density_plants_ha = st.slider(
        "Densidade de plantio (plantas/ha)", 30000, 90000, 62000, 1000
    )

sample = pd.DataFrame(
    [
        {
            "region": region,
            "rainfall_mm": rainfall_mm,
            "avg_temp_c": avg_temp_c,
            "soil_ph": soil_ph,
            "nitrogen_kg_ha": nitrogen_kg_ha,
            "pest_index": pest_index,
            "irrigation": irrigation,
            "seed_quality": seed_quality,
            "organic_matter_pct": organic_matter_pct,
            "plant_density_plants_ha": plant_density_plants_ha,
        }
    ]
)

prediction = float(model.predict(sample)[0])

st.subheader("Resultado")
st.metric("Produtividade prevista", f"{prediction:.2f} ton/ha")

if prediction >= 8:
    st.success("Cenario com alta produtividade estimada.")
elif prediction >= 6:
    st.info("Cenario com produtividade moderada.")
else:
    st.error("Cenario com risco de produtividade baixa.")

st.subheader("Entrada enviada ao modelo")
st.dataframe(sample, use_container_width=True)
