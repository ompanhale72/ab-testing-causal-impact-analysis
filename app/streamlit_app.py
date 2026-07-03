import os
import sys

import pandas as pd
import streamlit as st

# --------------------------------------------------
# Add project root to Python path
# --------------------------------------------------
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.append(PROJECT_ROOT)

# --------------------------------------------------
# Import project modules
# --------------------------------------------------
from src.causal_analysis import (
    average_treatment_effect,
    relative_treatment_effect,
    business_recommendation
)
from src.hypothesis_testing import (
    run_z_test,
    interpret_result,
    confidence_interval,
    calculate_lift
)

from src.visualization import (
    plot_conversion_rates,
    plot_conversion_by_day,
    plot_conversion_by_hour,
    plot_ads_distribution
)

# --------------------------------------------------
# Streamlit configuration
# --------------------------------------------------
st.set_page_config(
    page_title="A/B Testing Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 A/B Testing & Causal Impact Analysis")

st.markdown("""
This dashboard evaluates whether showing advertisements (`ad`)
produces better conversions than public service announcements (`psa`).
""")

# --------------------------------------------------
# Load dataset
# --------------------------------------------------
DATA_PATH = os.path.join(
    PROJECT_ROOT,
    "data",
    "marketing_AB.csv"
)

df = pd.read_csv(DATA_PATH)

# Remove unnecessary column if present
if "Unnamed: 0" in df.columns:
    df.drop("Unnamed: 0", axis=1, inplace=True)

# --------------------------------------------------
# Dataset preview
# --------------------------------------------------
st.header("Dataset Preview")

st.write(f"Rows: {df.shape[0]:,}")
st.write(f"Columns: {df.shape[1]}")

st.dataframe(df.head())

# --------------------------------------------------
# Statistical Analysis
# --------------------------------------------------
st.header("Statistical Analysis")

z_stat, p_value = run_z_test(df)
lift = calculate_lift(df)
low, high = confidence_interval(df)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Z Statistic",
        f"{z_stat:.4f}"
    )

with col2:
    st.metric(
        "P Value",
        f"{p_value:.8f}"
    )

with col3:
    st.metric(
        "Conversion Lift",
        f"{lift:.2f}%"
    )

st.subheader("Hypothesis Test Result")

if p_value < 0.05:
    st.success(interpret_result(p_value))
else:
    st.warning(interpret_result(p_value))

st.write(
    f"**95% Confidence Interval:** "
    f"({low:.5f}, {high:.5f})"
)

# --------------------------------------------------
# Conversion Rates
# --------------------------------------------------
st.header("Conversion Rates")

rates = df.groupby("test group")["converted"].mean()

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Ad Conversion Rate",
        f"{rates['ad']:.2%}"
    )

with col2:
    st.metric(
        "PSA Conversion Rate",
        f"{rates['psa']:.2%}"
    )

# --------------------------------------------------
# Visualizations
# --------------------------------------------------
st.header("Visualizations")

st.subheader("Ad vs PSA Conversion Rate")
st.pyplot(plot_conversion_rates(df))

st.subheader("Conversion Rate by Day")
st.pyplot(plot_conversion_by_day(df))

st.subheader("Conversion Rate by Hour")
st.pyplot(plot_conversion_by_hour(df))

st.subheader("Distribution of Ads Seen")
st.pyplot(plot_ads_distribution(df))

# --------------------------------------------------
# Business Insights
# --------------------------------------------------
st.header("Business Insights")

st.markdown(f"""
### Key Findings

- The advertisement campaign produced a **{lift:.2f}% conversion lift**.

- The hypothesis test yielded a **p-value of {p_value:.8f}**, indicating that the result is statistically significant.

- The 95% confidence interval for the difference in conversion rates is:

  **({low:.5f}, {high:.5f})**

### Recommendation

The organization should continue using advertisements because they significantly improve conversion performance compared to PSA campaigns.
""")
st.header("Causal Impact Analysis")

ate = average_treatment_effect(df)
relative_effect = relative_treatment_effect(df)

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Average Treatment Effect",
        f"{ate:.4%}"
    )

with col2:
    st.metric(
        "Relative Treatment Effect",
        f"{relative_effect:.2f}%"
    )

st.info(
    business_recommendation(df)
)