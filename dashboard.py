import streamlit as st
from organiser.storage import Storage
from organiser.service import OrganiserService

st.set_page_config(
    page_title="AI Organiser",
  
    layout="wide"
)

storage = Storage("organiser.db")

service = OrganiserService(
    llm=None,
    storage=storage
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
if page == "Dashboard":
    st.header("Dashboard Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Tasks", 0)

    with col2:
        st.metric("Open Tasks", 0)

    with col3:
        st.metric("Completed Tasks", 0)