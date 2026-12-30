import streamlit as st
from organiser.storage import Storage
from organiser.service import OrganiserService
from organiser import llm

st.set_page_config(
    page_title="AI Organiser",
  
    layout="wide"
)

storage = Storage("organiser.db")

service = OrganiserService(
    llm=llm,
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

    items = service.get_all_items()

    total_tasks = len(items)

    open_tasks = len(
        service.get_items_by_status("open")
    )

    completed_tasks = len(
        service.get_items_by_status("completed")
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Tasks", total_tasks)

    with col2:
        st.metric("Open Tasks", open_tasks)

    with col3:
        st.metric("Completed Tasks", completed_tasks)


if page == "Analyse Notes":
    st.header("Analyse Notes")

    st.write(
        "Enter your unstructured notes to generate "
        "a summary and extract action items."
    )

    notes = st.text_area(
        "Enter your notes",
        height=250,
        placeholder="Paste your meeting notes here..."
    )

    analyse_button = st.button("Analyse Notes")