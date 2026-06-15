import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Property Risk Assessment")

st.title("🏢 AI Commercial Property Risk Assessment Tool")

st.write(
    """
    This tool evaluates commercial property risks and generates
    recommendations based on user inputs.
    """
)

location = st.selectbox(
    "Property Location Risk Level",
    ["Low", "Medium", "High"]
)

building_age = st.number_input(
    "Building Age (Years)",
    min_value=0,
    max_value=100,
    value=10
)

occupancy = st.slider(
    "Occupancy Rate (%)",
    min_value=0,
    max_value=100,
    value=80
)

security_level = st.selectbox(
    "Security Controls",
    ["Poor", "Average", "Strong"]
)

def calculate_risk():
    score = 0

    if location == "High":
        score += 40
    elif location == "Medium":
        score += 20

    if building_age > 30:
        score += 25
    elif building_age > 15:
        score += 10

    if occupancy < 50:
        score += 15

    if security_level == "Poor":
        score += 30
    elif security_level == "Average":
        score += 15

    return score

if st.button("Generate Risk Assessment"):
    risk_score = calculate_risk()

    if risk_score < 30:
        risk_level = "LOW"
        recommendation = """
        Property presents relatively low operational and security risk.
        Continue periodic assessments and maintain current controls.
        """
    elif risk_score < 60:
        risk_level = "MEDIUM"
        recommendation = """
        Property presents moderate risk. Consider improving physical
        security, maintenance planning, and monitoring.
        """
    else:
        risk_level = "HIGH"
        recommendation = """
        Property presents elevated risk. Immediate review of security
        controls, facility operations, and risk management processes
        is recommended.
        """

    st.subheader("Assessment Results")
    st.metric("Risk Score", risk_score)
    st.metric("Risk Level", risk_level)

    st.write("### Recommendations")
    st.write(recommendation)

    report = pd.DataFrame({
        "Risk Score": [risk_score],
        "Risk Level": [risk_level]
    })

    st.download_button(
        "Download Report",
        report.to_csv(index=False),
        "risk_report.csv",
        "text/csv"
    )
