import streamlit as st

from organiser import llm
from organiser.service import OrganiserService
from organiser.storage import Storage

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
    service.get_items_by_status("done")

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
    if analyse_button:
        if not notes.strip():
            st.warning("Please enter some notes first.")

        else:
            try:
                with st.spinner("Analysing your notes..."):
                    result = service.process_note(notes)

                st.success("Notes analysed and saved successfully!")

                st.subheader("Summary")
                st.write(result["summary"])

                st.subheader("Category")
                st.write(result["category"])

                st.subheader("Action Items")

                for item in result["action_items"]:
                    st.write(item["task"])

            except (ValueError, RuntimeError) as e:
                
                    st.error(f"Something went wrong: {e}")
if page == "Action Items":
    st.header("Action Items")

    status_filter = st.selectbox(
        "Filter by status",
        ["All", "Open", "Done"]
    )

    if status_filter == "All":
        items = service.get_all_items()

    elif status_filter == "Open":
        items = service.get_items_by_status("open")

    else:
        items = service.get_items_by_status("done")

    if not items:
        st.info("No action items found.")

    else:
        for item in items:
            st.subheader(item["task"])

            st.write(f"Owner: {item['owner'] or 'Not assigned'}")
            st.write(f"Due date: {item['due_date'] or 'Not specified'}")
            st.write(f"Priority: {item['priority']}")
            st.write(f"Status: {item['status']}")

            if item["status"] == "open" and st.button(
                "Mark as Done",
                key=f"done_{item['id']}"
            ):
                service.complete_item(item["id"])
                st.rerun()

if page == "Saved Notes":
    st.header("Saved Notes")

    notes = service.get_all_notes()

    if not notes:
        st.info("No saved notes found.")
    else:
        for note in notes:
            st.subheader(note["summary"])
            st.write(f"Category: {note['category']}")

            items = service.get_items_by_note_id(note["id"])

            st.write("**Action Items:**")

            if not items:
                st.info("No action items found.")
            else:
                for item in items:
                    st.write(f"- {item['task']}")
                    st.write(f"  Status: {item['status']}")

            st.divider()
                