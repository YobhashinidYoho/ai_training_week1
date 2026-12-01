import streamlit as st

st.title("Employee Attrition Dashboard")
st.write("Two key charts from the IBM HR Employee Attrition analysis.")

st.subheader("Attrition Rate by Department")
st.image("reports/figures/01_bar_attrition_by_department.png")
st.write("Sales has the highest attrition rate.")

st.subheader("Attrition Rate by Years at Company")
st.image("reports/figures/04_line_attrition_by_years.png")
st.write("Most employees leave in their first 1-2 years.")