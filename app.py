import streamlit as st

st.set_page_config(page_title="Citizen First AI Welfare", layout="centered")

st.title("🌍 Citizen-First AI Welfare Platform")
st.write("Check government benefits you may qualify for")

lang = st.selectbox("Select Language", ["English", "Hindi", "Tamil"])

st.header("Citizen Details")
age = st.number_input("Age", min_value=0, max_value=120)
income = st.number_input("Monthly Income", min_value=0)
employed = st.selectbox("Currently Employed?", ["Yes", "No"])
disability = st.selectbox("Any Disability?", ["No", "Yes"])

if st.button("Check Eligibility"):
    st.subheader("Eligibility Results")

    eligible = []
    not_eligible = []

    if age >= 60 and income < 15000:
        eligible.append("Senior Citizen Pension")
    else:
        not_eligible.append("Senior Citizen Pension")

    if employed == "No":
        eligible.append("Employment Assistance Scheme")
    else:
        not_eligible.append("Employment Assistance Scheme")

    if disability == "Yes":
        eligible.append("Disability Support Scheme")

    st.success("✅ Eligible Schemes")
    for e in eligible:
        st.write("✔", e)

    st.error("❌ Not Eligible")
    for n in not_eligible:
        st.write("✖", n)

    st.info("AI Explanation: Decisions are based on age, income, employment, and disability status.")