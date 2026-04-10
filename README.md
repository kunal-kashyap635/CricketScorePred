# 🏏 AI-Powered Cricket Score Prediction

An end-to-end **Machine Learning project** that predicts cricket scores across multiple formats — **IPL, BBL, T20, and ODI** — using **XGBoost Regressor**.

This project covers the full ML lifecycle:  
📊 Data Collection → 🧹 Data Processing → 🤖 Model Training → 📈 Streamlit App

---

## 🚀 Features

- 🔮 Predicts final scores for:
  - IPL
  - BBL
  - T20 Internationals
  - ODI Matches  
- ⚡ Built using **XGBoost Regressor**
- 📂 Clean and modular pipeline
- 📓 Jupyter notebooks for each step
- 🌐 Interactive UI using **Streamlit**

---

## 📁 Project Structure

```
CRICKETSCOREPREDICTION/
│
├── data/
│   ├── picklefile/        # Saved encoders, scalers
│   ├── processed/         # Cleaned datasets
│   └── raw/               # Raw datasets
│
├── env/                   # Virtual environment (optional)
│
├── model/
│   ├── bbl_model.pkl
│   ├── ipl_model.pkl
│   ├── odi_model.pkl
│   └── t20_model.pkl
│
├── notebooks/
│   ├── BBL-data-extraction.ipynb
│   ├── IPL-data-extraction.ipynb
│   ├── ODI-data-extraction.ipynb
│   ├── t20-data-extraction.ipynb
│   ├── gettingdata.ipynb
│   └── model.ipynb
│
├── app.py                 # Streamlit app
├── requirements.txt
└── README.md
```

---

## 🧠 Model Details

- Algorithm: **XGBoost Regressor**
- Problem Type: Regression
- Goal: Predict final match score

### Input Features:
- Batting team  
- Bowling team  
- Overs  
- Current runs  
- Wickets  
- (Optional) Venue  

---

## ⚙️ Installation

```bash
# Clone the repository
git clone https://github.com/your-username/cricket-score-prediction.git

# Go to project folder
cd cricket-score-prediction

# Create virtual environment (optional)
python -m venv env

# Activate environment

# Windows
env\Scripts\activate

# Mac/Linux
source env/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## ▶️ Run the App (Streamlit)

```bash
streamlit run app.py
```

App will open in your browser 🚀

---

## 📊 Workflow

### 1️⃣ Data Collection
Run notebooks:
- `gettingdata.ipynb`
- Format-specific extraction notebooks (IPL, BBL, ODI, T20)

### 2️⃣ Data Processing
- Clean raw data  
- Feature engineering  
- Save into `data/processed/`

### 3️⃣ Model Training
- Open `model.ipynb`  
- Train XGBoost models  
- Save models in `/model`

### 4️⃣ Prediction
- Load trained models  
- Use Streamlit UI for input  
- Get predicted score instantly  

---

## 📌 Example Input

```
Batting Team: India
Bowling Team: Australia
Overs: 10.2
Current Score: 85
Wickets: 2
```

---

## 📈 Tech Stack

- Python 🐍  
- Pandas & NumPy  
- Scikit-learn  
- XGBoost  
- Streamlit  
- Jupyter Notebook  

---

## 🔮 Future Improvements

- Add Deep Learning models (LSTM)  
- Real-time match prediction  
- Deploy app online (Streamlit Cloud / Render)  
- Add player-level analytics  

---

## 👨‍💻 Author

**Kunal Kashyap**