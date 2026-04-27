from pathlib import Path

import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_PATH = BASE_DIR / "data" / "raw" / "agro_productivity.csv"


def build_dataset(rows: int = 1200, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    regions = np.array(["Centro-Oeste", "Sudeste", "Sul", "Nordeste", "Norte"])
    region = rng.choice(regions, size=rows, p=[0.28, 0.2, 0.22, 0.18, 0.12])
    rainfall_mm = rng.normal(980, 220, rows).clip(250, 1800)
    avg_temp_c = rng.normal(24.8, 3.8, rows).clip(12, 38)
    soil_ph = rng.normal(6.0, 0.55, rows).clip(4.2, 7.8)
    nitrogen_kg_ha = rng.normal(135, 38, rows).clip(20, 260)
    pest_index = rng.normal(3.4, 1.9, rows).clip(0, 10)
    irrigation = rng.choice(["sim", "nao"], size=rows, p=[0.42, 0.58])
    seed_quality = rng.normal(80, 9, rows).clip(50, 100)
    organic_matter_pct = rng.normal(3.2, 1.0, rows).clip(1.0, 8.0)
    plant_density_plants_ha = rng.normal(62000, 9000, rows).clip(30000, 90000)

    region_bonus = {
        "Centro-Oeste": 0.7,
        "Sudeste": 0.45,
        "Sul": 0.6,
        "Nordeste": -0.1,
        "Norte": 0.05,
    }

    productivity = (
        2.3
        + (rainfall_mm / 1000) * 1.5
        + np.maximum(0, 1.1 - np.abs(avg_temp_c - 25) / 12)
        + np.maximum(0, 1.0 - np.abs(soil_ph - 6.1))
        + (nitrogen_kg_ha / 220) * 1.4
        - (pest_index / 10) * 1.6
        + np.where(irrigation == "sim", 0.9, 0.0)
        + (seed_quality / 100) * 1.2
        + (organic_matter_pct / 8) * 1.1
        + ((plant_density_plants_ha - 30000) / 60000) * 0.5
        + np.vectorize(region_bonus.get)(region)
        + rng.normal(0, 0.35, rows)
    ).clip(2.0, 11.5)

    return pd.DataFrame(
        {
            "region": region,
            "rainfall_mm": rainfall_mm.round(1),
            "avg_temp_c": avg_temp_c.round(1),
            "soil_ph": soil_ph.round(2),
            "nitrogen_kg_ha": nitrogen_kg_ha.round(1),
            "pest_index": pest_index.round(2),
            "irrigation": irrigation,
            "seed_quality": seed_quality.round(1),
            "organic_matter_pct": organic_matter_pct.round(2),
            "plant_density_plants_ha": plant_density_plants_ha.round(0).astype(int),
            "productivity_ton_ha": productivity.round(2),
        }
    )


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    dataset = build_dataset()
    dataset.to_csv(OUTPUT_PATH, index=False)
    print(f"Dataset gerado com {len(dataset)} linhas em: {OUTPUT_PATH}")
    print(dataset.head(5).to_string(index=False))


if __name__ == "__main__":
    main()
