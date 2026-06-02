import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title("Task Manager")
st.header("Create a Task")
title = st.text_input("Title")
description = st.text_area("Description")
status = st.selectbox("Status", ["pending", "in progress", "completed"], index=0)

if st.button("Create Task"):
    data = {
        "title": title,
        "description": description,
        "status": status
    }
    response = requests.post(f"{API_URL}/tasks/", json=data)
    if response.status_code == 200:
        st.success("Task created successfully!")
    else:
        st.error(f"Error creating task: {response.status_code}")

st.header("ALL TASKS")
if st.button("Load Tasks"):
    response = requests.get(f"{API_URL}/tasks/")
    tasks = response.json()
    st.write(tasks)