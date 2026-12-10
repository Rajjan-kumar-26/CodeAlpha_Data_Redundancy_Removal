
import streamlit as st
import os

from duplicate_checker import find_duplicates
from s3_handler import upload_file, test_s3_connection

# Page Configuration
st.set_page_config(
    page_title="Data Redundancy Removal System",
    page_icon="☁️",
    layout="wide"
)

# Dashboard Header
st.title("☁️ Data Redundancy Removal System")
st.write("Detect duplicate files and upload unique files to AWS S3.")

st.divider()

# Create upload folder
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# AWS Connection Status
connected, message = test_s3_connection()

if connected:
    st.success(message)
else:
    st.error(message)

st.divider()

# File Upload
st.subheader("📁 Upload Your Files")

uploaded_files = st.file_uploader(
    "Choose multiple files",
    accept_multiple_files=True
)

if uploaded_files:
    for file in uploaded_files:
        file_path = os.path.join(UPLOAD_FOLDER, file.name)

        with open(file_path, "wb") as f:
            f.write(file.getbuffer())

    st.success(f"{len(uploaded_files)} files uploaded for scanning.")

    if st.button("🔍 Scan Duplicate Files"):
        unique_files, duplicates = find_duplicates(UPLOAD_FOLDER)

        st.session_state["unique_files"] = unique_files
        st.session_state["duplicates"] = duplicates

        st.success("File scanning completed!")

if "unique_files" in st.session_state:

    unique_files = st.session_state["unique_files"]
    duplicates = st.session_state["duplicates"]

    col1, col2 = st.columns(2)

    col1.metric("Unique Files", len(unique_files))
    col2.metric("Duplicate Files", len(duplicates))

    st.divider()

    st.subheader("📋 Duplicate File Report")

    if duplicates:
        for item in duplicates:
            st.warning(
                f'{item["file"]} is duplicate of {item["duplicate_of"]}'
            )
    else:
        st.info("No duplicate files found.")

    st.divider()

    st.subheader("☁️ Upload Unique Files to AWS S3")

    if st.button("Upload Unique Files to S3"):

        for file_path in unique_files:

            success, result = upload_file(file_path)

            if success:
                st.success(result)
            else:
                st.error(result)
