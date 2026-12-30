import streamlit as st

st.set_page_config(
    page_title="AI Organiser",
  
    layout="wide"
)

st.title("AI Organiser")

st.write("Turn unstructured notes into organised tasks.")

st.divider()

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a page",
    [
        "Dashboard",
        "Analyse Notes",
        "Action Items",
        "Saved Notes"
    ]
)