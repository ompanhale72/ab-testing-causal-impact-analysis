# 📊 A/B Testing & Causal Impact Analysis

Interactive dashboard for analyzing marketing experiments using hypothesis testing, confidence intervals, effect size analysis, statistical power, and causal inference techniques.

---

## 🚀 Project Overview

Organizations frequently launch new campaigns and features, but determining whether changes genuinely improve business metrics requires rigorous experimentation.

This project evaluates the impact of advertisement campaigns using A/B testing methodologies and causal analysis to distinguish meaningful improvements from random variation.

---

## 🎯 Business Problem

**Question:**

> Does showing advertisements (`ad`) increase conversion rates compared to public service announcements (`psa`)?

The project applies statistical methods to answer this question with confidence and provide actionable recommendations.

---

## 🛠 Tech Stack

- Python
- Pandas
- NumPy
- SciPy
- Statsmodels
- Matplotlib
- Streamlit
- Jupyter Notebook

---

## 📂 Project Structure

```text
ab-testing-project/

├── app/
│   └── streamlit_app.py
│
├── data/
│   └── marketing_AB.csv
│
├── notebooks/
│   └── eda.ipynb
│
├── src/
│   ├── __init__.py
│   ├── hypothesis_testing.py
│   ├── power_analysis.py
│   ├── visualization.py
│   └── causal_analysis.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📈 Features

✅ Exploratory Data Analysis (EDA)

✅ Two-Proportion Z-Test

✅ Hypothesis Testing

✅ 95% Confidence Intervals

✅ Conversion Lift Analysis

✅ Cohen's h Effect Size

✅ Statistical Power Analysis

✅ Minimum Sample Size Estimation

✅ Average Treatment Effect (ATE)

✅ Interactive Streamlit Dashboard

---

## 📊 Dataset

**Marketing A/B Testing Dataset**

- 588,101 users
- Ad Group (Treatment)
- PSA Group (Control)
- Conversion outcomes
- Ad exposure information

---

## 🔬 Statistical Techniques Used

| Technique | Purpose |
|-----------|----------|
| Z-Test | Compare conversion rates |
| Confidence Interval | Estimate uncertainty |
| Conversion Lift | Business impact measurement |
| Cohen's h | Effect size |
| Power Analysis | Validate experiment design |
| ATE | Estimate causal effect |

---
## 🏗 Architecture

```text
Dataset
   ↓
EDA (Jupyter)
   ↓
Hypothesis Testing
   ↓
Power Analysis
   ↓
Causal Analysis
   ↓
Visualization Module
   ↓
Streamlit Dashboard
```

## 📌 Key Findings

- Advertisement campaigns significantly improved conversions.
- The observed improvement was statistically significant (p < 0.05).
- Statistical power exceeded recommended thresholds.
- The experiment contained sufficient users to detect meaningful changes.
- Average Treatment Effect confirmed a positive causal impact.

---

## 💻 Run Locally

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/ab-testing-causal-impact-analysis.git
```

### Move into project directory

```bash
cd ab-testing-causal-impact-analysis
```

### Create virtual environment

```bash
python -m venv venv
```

### Activate environment

Windows:

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Launch dashboard

```bash
streamlit run app/streamlit_app.py
```

---





## 📄 Resume Highlights

- Designed and analyzed controlled experiments involving 500K+ users to evaluate advertising effectiveness.
- Applied hypothesis testing, confidence intervals, and statistical power analysis to distinguish meaningful improvements from random variation.
- Estimated Average Treatment Effect (ATE) to quantify causal impact and provide business recommendations.
- Developed an interactive Streamlit dashboard for experiment monitoring and automated reporting.

---

## 👨‍💻 Author

Om Panhale