from pathlib import Path

import joblib
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = BASE_DIR / "models" / "agro_productivity_model.joblib"


def build_sample() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "region": "Centro-Oeste",
                "rainfall_mm": 1100,
                "avg_temp_c": 25.5,
                "soil_ph": 6.2,
                "nitrogen_kg_ha": 150,
                "pest_index": 2.5,
                "irrigation": "sim",
                "seed_quality": 88,
                "organic_matter_pct": 4.1,
                "plant_density_plants_ha": 64000,
            }
        ]
    )


def main() -> None:
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Modelo nao encontrado em {MODEL_PATH}. Rode src/train_model.py antes."
        )

    model = joblib.load(MODEL_PATH)
    sample = build_sample()
    prediction = float(model.predict(sample)[0])

    print("Cenario avaliado:")
    print(sample.to_string(index=False))
    print(f"\nProdutividade prevista: {prediction:.2f} ton/ha")

    if prediction >= 8:
        print("Classificacao: alta produtividade esperada")
    elif prediction >= 6:
        print("Classificacao: produtividade moderada")
    else:
        print("Classificacao: risco de produtividade baixa")


if __name__ == "__main__":
    main()
