import streamlit as st
from database import create_table, add_task, get_tasks, complete_task, delay_task

st.title("AI Companion for ADHD")

create_table()

task = st.text_input("Add a new task")

if st.button("Create Task"):
    if task:
        add_task(task)
        st.success("Task added successfully!")

from database import complete_task, delay_task

st.subheader("Your Tasks")

tasks = get_tasks()

for task in tasks:
    task_id = task[0]
    title = task[1]
    status = task[2]
    delay_count = task[3]

    st.write(f"{task_id} - {title} ({status}) | Delays: {delay_count}")
    if delay_count >= 3 and status == "open":
        st.warning("This task has been delayed multiple times.")
        st.info("Would you like to break it into smaller steps?")
    col1, col2 = st.columns(2)

    with col1:
        if st.button(f"Done {task_id}"):
            complete_task(task_id)
            st.rerun()

    with col2:
        if st.button(f"Delay {task_id}"):
            delay_task(task_id)
            st.rerun()