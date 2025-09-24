import os
import streamlit as st
import requests

# Read API base URL from environment, defaulting to local FastAPI
BASE_URL = os.getenv("UI_BASE_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="PowerPoint File Generator",
    layout="wide"
)

st.title("AI-Based PowerPoint File Generator")
st.write("Upload files, summarize content, and generate new presentations using Groq + FastAPI.")

uploaded_file = st.file_uploader(
    "Upload a document (TXT, PDF, DOCX, CSV)", 
    type=["txt", "pdf", "docx", "csv"]
)

if uploaded_file is not None:
    st.success(f"Uploaded file: {uploaded_file.name}")

    # Send uploaded file to FastAPI backend
    files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
    upload_response = requests.post(f"{BASE_URL}/api/upload/", files=files)

    if upload_response.status_code == 200:
        st.success("File uploaded successfully!")

        if st.button("Generate Presentation"):
            generate_response = requests.post(f"{BASE_URL}/api/generate/")

            if generate_response.status_code == 200:
                st.success("Presentation generated successfully!")
                st.write(generate_response.json())

                # Add download button
                download_response = requests.get(f"{BASE_URL}/api/download/")
                if download_response.status_code == 200:
                    st.download_button(
                        label="Download Presentation",
                        data=download_response.content,
                        file_name="generated.pptx",
                        mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                    )
                else:
                    st.error("Failed to fetch the generated presentation.")
            else:
                st.error("Failed to generate presentation.")
    else:
        st.error("File upload failed.")
