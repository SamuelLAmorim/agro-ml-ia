# Projeto Agro ML IA

Projeto inicial de dados, machine learning e IA aplicado ao agro, com foco em previsao de produtividade agricola.

## O que este projeto entrega

- Geracao de dados sinteticos para safras.
- Treino de modelo de regressao para prever produtividade (`ton/ha`).
- Salvamento do modelo treinado em `models/agro_productivity_model.joblib`.
- Script de previsao por linha de comando.
- App simples em Streamlit para testar cenarios.

## Estrutura

```text
agro-ml-ia/
  app.py
  README.md
  requirements.txt
  data/raw/
  models/
  src/
    generate_dataset.py
    train_model.py
    predict.py
```

## Caso o comando python nao funcione

No seu Windows, voce pode usar o Python do Anaconda:

```powershell
C:\Users\Samuel\anaconda3\python.exe --version
```

E o `pip` correspondente:

```powershell
C:\Users\Samuel\anaconda3\Scripts\pip.exe install -r requirements.txt
```

## Como rodar

Entre na pasta do projeto:

```powershell
cd C:\Users\Samuel\Downloads\agro-ml-ia
```

Instale as dependencias:

```powershell
C:\Users\Samuel\anaconda3\Scripts\pip.exe install -r requirements.txt
```

### 1. Gerar dataset

```powershell
C:\Users\Samuel\anaconda3\python.exe src\generate_dataset.py
```

Isso cria:

```text
data/raw/agro_productivity.csv
```

### 2. Treinar o modelo

```powershell
C:\Users\Samuel\anaconda3\python.exe src\train_model.py
```

Arquivos gerados:

- `models/agro_productivity_model.joblib`
- `models/metrics.json`

### 3. Fazer uma previsao no terminal

```powershell
C:\Users\Samuel\anaconda3\python.exe src\predict.py
```

### 4. Abrir a interface web

```powershell
streamlit run app.py
```

Se `streamlit` nao estiver no PATH:

```powershell
C:\Users\Samuel\anaconda3\python.exe -m streamlit run app.py
```

## Variaveis utilizadas

- `region`: regiao agricola
- `rainfall_mm`: chuva acumulada
- `avg_temp_c`: temperatura media
- `soil_ph`: pH do solo
- `nitrogen_kg_ha`: nitrogenio aplicado
- `pest_index`: pressao de pragas
- `irrigation`: possui irrigacao
- `seed_quality`: qualidade da semente
- `organic_matter_pct`: materia organica
- `plant_density_plants_ha`: densidade de plantio

## Ideias para evoluir

- Trocar os dados sinteticos por dados reais de milho, soja ou cafe.
- Adicionar classificacao de risco de quebra de safra.
- Incluir visoes de clima por municipio.
- Conectar com APIs de clima e mercado.
- Criar agente de IA para recomendar manejo.
