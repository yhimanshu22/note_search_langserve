import streamlit as st
import requests
import os

# Backend API URL
API_URL = "http://localhost:8081"

st.set_page_config(page_title="Smart Notes Search", layout="wide")

st.title("📚 Smart Notes Search + Summarizer")
st.markdown("Upload your notes (PDF/TXT) and ask questions or get summaries.")

# Sidebar for File Upload
with st.sidebar:
    st.header("Upload Notes")
    uploaded_file = st.file_uploader("Choose a file", type=["pdf", "txt"])
    
    if uploaded_file is not None:
        if st.button("Process Notes"):
            with st.spinner("Processing..."):
                files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
                try:
                    response = requests.post(f"{API_URL}/ingest", files=files)
                    if response.status_code == 200:
                        st.success(f"✅ {response.json()['message']}")
                        st.info(f"Chunks created: {response.json()['chunks']}")
                    else:
                        st.error(f"Error: {response.text}")
                except Exception as e:
                    st.error(f"Connection Error: {e}")

# Main Area for Search
st.divider()

question = st.text_input("Ask a question about your notes:", placeholder="e.g., Summarize the key concepts...")

if st.button("Search"):
    if question:
        with st.spinner("Thinking..."):
            try:
                # LangServe Invoke Endpoint
                payload = {"input": {"question": question}}
                response = requests.post(f"{API_URL}/search/invoke", json=payload)
                
                if response.status_code == 200:
                    result = response.json()
                    answer = result.get("output", {}).get("answer", "No answer found.")
                    st.markdown("### 🤖 Answer:")
                    st.write(answer)
                    
                    # Optional: Show retrieved context
                    with st.expander("View Retrieved Context"):
                        context = result.get("output", {}).get("context", [])
                        for i, doc in enumerate(context):
                            st.markdown(f"**Source {i+1}:**")
                            st.text(doc.get("page_content", "")[:500] + "...")
                else:
                    st.error(f"Error: {response.text}")
            except Exception as e:
                st.error(f"Connection Error: {e}")
    else:
        st.warning("Please enter a question.")
