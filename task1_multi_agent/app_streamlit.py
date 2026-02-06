import streamlit as st
from orchestrator import run_orchestrator

st.set_page_config(page_title="Company Intelligence Agents", page_icon="📈")

st.title("Company Intelligence Agentic System")
st.write("Two collaborating agents: Data Collector and Analyst.")

company = st.text_input("Enter company name", "OpenAI")

if st.button("Generate Market Summary"):
    with st.spinner("Running multi-agent workflow..."):
        result = run_orchestrator(company)
    st.subheader("Final Report")
    st.markdown(result)
