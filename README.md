# 🌾 Agro ML IA

Plataforma inicial de **Ciência de Dados, Machine Learning e Inteligência Artificial aplicada ao agronegócio**, com foco em **previsão de produtividade agrícola** a partir de variáveis ambientais, operacionais e de manejo.

---

## 🚀 Objetivo do Projeto

Este projeto simula um pipeline real de análise preditiva para o agro, permitindo:

- Geração de dados sintéticos de safras
- Treinamento de modelo de regressão para previsão de produtividade (`ton/ha`)
- Avaliação de desempenho do modelo
- Predições via terminal
- Interface interativa com Streamlit para simulação de cenários

---

# 📦 Principais Entregas

## ✅ Funcionalidades atuais

- **Dataset sintético agrícola** com múltiplas variáveis
- **Treinamento automatizado** de modelo preditivo
- **Persistência de modelo** com `joblib`
- **Métricas salvas em JSON**
- **Predição por linha de comando**
- **Dashboard web com Streamlit**

---

# 🗂️ Estrutura do Projeto

```text
agro-ml-ia/
│
├── app.py                         # Interface Streamlit
├── README.md                      # Documentação principal
├── requirements.txt               # Dependências
│
├── data/
│   └── raw/
│       └── agro_productivity.csv  # Dataset gerado
│
├── models/
│   ├── agro_productivity_model.joblib
│   └── metrics.json
│
└── src/
    ├── generate_dataset.py        # Geração de dados sintéticos
    ├── train_model.py             # Treinamento do modelo
    └── predict.py                 # Predição via terminal
```

---

## ⚙️ Requisitos
Python 3.9+
Anaconda (recomendado no Windows)


## Caso o comando python nao funcione

No seu Windows, voce pode usar o Python do Anaconda:

```powershell
C: ...\anaconda3\python.exe --version
```

E o `pip` correspondente:

```powershell
C: ...\anaconda3\Scripts\pip.exe install -r requirements.txt
```

## Como rodar

Entre na pasta do projeto:

```powershell
cd C: ...\Downloads\agro-ml-ia
```

Instale as dependencias:

```powershell
C: ...\anaconda3\Scripts\pip.exe install -r requirements.txt
```

### 1. Gerar dataset

```powershell
C: ...\anaconda3\python.exe src\generate_dataset.py
```

Isso cria:

```text
data/raw/agro_productivity.csv
```

### 2. Treinar o modelo

```powershell
C: ...\anaconda3\python.exe src\train_model.py
```

Arquivos gerados:

- `models/agro_productivity_model.joblib`
- `models/metrics.json`

### 3. Fazer uma previsao no terminal

```powershell
C: ...\anaconda3\python.exe src\predict.py
```

### 4. Abrir a interface web

```powershell
streamlit run app.py
```

Se `streamlit` nao estiver no PATH:

```powershell
C: ...\anaconda3\python.exe -m streamlit run app.py
```

---

## 📊 Variáveis Utilizadas

| Variável | Descrição |
|---------|------------|
| `region` | Região agrícola |
| `rainfall_mm` | Chuva acumulada |
| `avg_temp_c` | Temperatura média |
| `soil_ph` | pH do solo |
| `nitrogen_kg_ha` | Nitrogênio aplicado |
| `pest_index` | Índice de pressão de pragas |
| `irrigation` | Presença de irrigação |
| `seed_quality` | Qualidade da semente |
| `organic_matter_pct` | Matéria orgânica |
| `plant_density_plants_ha` | Densidade de plantio |

---

## 🧠 Stack Tecnológica

- Python  
- Pandas  
- NumPy  
- Scikit-learn  
- Joblib  
- Streamlit  

---

## 📌 Próximas Evoluções

### 🔬 Expansão técnica
- Substituir dados sintéticos por dados reais (milho, soja, café)  
- Integrar APIs climáticas  
- Incluir preços de mercado  
- Modelos mais robustos (XGBoost, Random Forest, LightGBM)  
- Classificação de risco de quebra de safra  

### 🌍 Expansão de produto
- Dashboard por município  
- Recomendação de manejo com IA  
- Sistema SaaS para produtores  
- Integração com sensores e agricultura de precisão  

---

## 🎯 Visão Estratégica

**Agro ML IA** pode evoluir de projeto educacional para uma plataforma de inteligência agrícola orientada a:

### → Produtividade  
### → Previsibilidade  
### → Redução de risco  
### → Tomada de decisão baseada em dados  

---

## 📄 Licença

MIT License — uso livre para fins acadêmicos, experimentais e de desenvolvimento.

---

## 👨‍💻 Desenvolvido por

**Samuel Amorim**  
Projeto voltado à interseção entre **IA, Machine Learning e Agronegócio**.