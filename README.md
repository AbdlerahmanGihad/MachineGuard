# ⚙️ MachineGuard
### Predictive Maintenance & Failure Intelligence

MachineGuard is a Machine Learning project designed to predict the **Remaining Useful Life (RUL)** of aircraft engines using sensor measurements from the NASA C-MAPSS dataset.

The project uses traditional Machine Learning algorithms to estimate how many operational cycles remain before an engine reaches failure, helping support predictive maintenance decisions.

## 🎯 Project Objectives

- Predict the Remaining Useful Life of aircraft engines.
- Analyze sensor behavior and degradation patterns.
- Apply feature engineering to improve prediction performance.
- Compare multiple Machine Learning algorithms.
- Optimize model performance using hyperparameter tuning and RUL capping.
- Build an interactive dashboard for engine health monitoring.

## 📊 Dataset

**NASA C-MAPSS — FD001**

The dataset contains simulated turbofan engine degradation data.

- Training engines: 100
- Training observations: 20,631
- Test engines: 100
- Test observations: 13,096
- Original features: 3 operational settings and 21 sensors.

## 🔧 Project Workflow

1. Data Understanding and Exploratory Data Analysis
2. Data Preprocessing
3. Feature Engineering
4. Model Training and Comparison
5. Hyperparameter Tuning
6. Model Evaluation
7. Model Improvement
8. Final Model Analysis and Explainability
9. Prediction Pipeline
10. Interactive Streamlit Dashboard

## 🧠 Machine Learning Models

The project explores:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor
- XGBoost Regressor

The final model is a tuned, RUL-capped Gradient Boosting Regressor.

**This project uses traditional Machine Learning, not Deep Learning.**

## ⚙️ Feature Engineering

The engineered features include:

- Original sensor measurements
- Rolling Mean (window = 5)
- Rolling Standard Deviation (window = 5)
- Sensor Trend (difference between consecutive cycles)

Final feature count: **63 features**.

## 📈 Final Model Performance

Official evaluation on the NASA FD001 test set:

| Metric | Capped Baseline | Tuned Capped |
|---|---:|---:|
| MAE | 13.35 | 13.62 |
| RMSE | 18.58 | 18.70 |
| R² | 0.8001 | 0.7975 |
| NASA Score | 1005.86 | 932.69 |

The tuned model achieved a lower NASA Score, while the capped baseline achieved slightly better MAE, RMSE, and R².

The tuned capped model is used in the application.

## 🖥️ Interactive Dashboard

MachineGuard provides a Streamlit dashboard that allows users to:

- Upload engine sensor data.
- Predict RUL for multiple engines.
- Classify engine conditions as Critical, Warning, or Healthy.
- View maintenance priorities.
- Visualize engine predictions.
- Monitor maintenance alerts.
- Download prediction results as CSV.

The status thresholds are project-defined:
- Critical: RUL ≤ 30 cycles
- Warning: 30 < RUL ≤ 70 cycles
- Healthy: RUL > 70 cycles

## 📁 Project Structure

```text
MachineGuard/
│
├── app.py
├── test_pipeline.py
├── requirements.txt
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_preprocessing.ipynb
│   ├── 03_feature_engineering.ipynb
│   ├── 04_model_training_and_tuning.ipynb
│   ├── 05_model_evaluation.ipynb
│   ├── 06_model_improvement.ipynb
│   └── 07_final_model_analysis.ipynb
│
├── reports/
│
└── src/
    ├── __init__.py
    ├── preprocessing.py
    ├── feature_engineering.py
    └── prediction.py
```

## 🚀 Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/AbdlerahmanGihad/MachineGuard.git
cd MachineGuard
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the dashboard

```bash
python -m streamlit run app.py
```

### 4. Upload your engine sensor data

Upload a NASA C-MAPSS FD001 `.txt` file or a CSV containing the required raw sensor columns.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Joblib
- Streamlit
- Plotly
- Jupyter Notebook
- Git & GitHub

## 👨‍💻 Author

**Abdlerahman Gihad**

GitHub: [AbdlerahmanGihad](https://github.com/AbdlerahmanGihad)

---

*MachineGuard — Turning engine sensor data into predictive maintenance intelligence.*