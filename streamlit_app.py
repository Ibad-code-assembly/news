import streamlit as st
import requests
import json
from datetime import datetime

st.set_page_config(
    page_title="Smart News Summarizer",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.title("📰 Smart News Summarizer")
st.markdown("Fetch top news articles and summarize them with AI")

# Configuration
API_URL = "http://localhost:5000/api/summarize"
HEALTH_CHECK_URL = "http://localhost:5000/api/health"

# Check if backend is running
def check_backend():
    try:
        response = requests.get(HEALTH_CHECK_URL, timeout=2)
        return response.status_code == 200
    except:
        return False

# Sidebar info
with st.sidebar:
    st.header("ℹ️ Info")
    st.markdown("""
    ### How it works:
    1. Enter a news topic
    2. Click "Summarize"
    3. AI summarizes top articles
    4. View summaries and download report

    ### Requirements:
    - Flask backend running on port 5000
    - Ollama running (llama3 model)
    - Valid NewsAPI key in .env
    """)

    backend_status = "🟢 Online" if check_backend() else "🔴 Offline"
    st.metric("Backend Status", backend_status)

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    topic = st.text_input(
        "📌 Enter a news topic:",
        placeholder="e.g., artificial intelligence, climate change, sports",
        key="topic_input"
    )

with col2:
    st.write("")
    st.write("")
    submit_button = st.button("🔍 Summarize", use_container_width=True)

# Session state to track progress
if "loading" not in st.session_state:
    st.session_state.loading = False
if "result" not in st.session_state:
    st.session_state.result = None
if "error" not in st.session_state:
    st.session_state.error = None

# Handle submission
if submit_button:
    if not topic or not topic.strip():
        st.error("❌ Please enter a topic")
    elif not check_backend():
        st.error("""
        ❌ Backend is offline!

        Start the Flask backend:
        ```bash
        python src/api.py
        ```
        Then refresh this page.
        """)
    else:
        st.session_state.loading = True
        st.session_state.error = None
        st.session_state.result = None

# Show progress and fetch results
if st.session_state.loading:
    progress_container = st.container()

    with progress_container:
        with st.spinner("🔄 Fetching articles..."):
            try:
                response = requests.post(
                    API_URL,
                    json={"topic": topic.strip()},
                    timeout=300
                )

                if response.status_code == 200:
                    data = response.json()
                    st.session_state.result = data
                    st.session_state.error = None
                    st.session_state.loading = False
                    st.rerun()
                else:
                    error_data = response.json()
                    st.session_state.error = error_data.get("message", "Unknown error")
                    st.session_state.loading = False
                    st.rerun()
            except requests.exceptions.Timeout:
                st.session_state.error = "⏱️ Request timed out. Summarization took too long."
                st.session_state.loading = False
                st.rerun()
            except requests.exceptions.ConnectionError:
                st.session_state.error = "🔴 Cannot connect to backend. Is Flask running on port 5000?"
                st.session_state.loading = False
                st.rerun()
            except Exception as e:
                st.session_state.error = f"❌ Error: {str(e)}"
                st.session_state.loading = False
                st.rerun()

# Display error
if st.session_state.error:
    st.error(f"**Error:** {st.session_state.error}")

# Display results
if st.session_state.result and st.session_state.result.get("status") == "success":
    data = st.session_state.result.get("data", {})

    # Summary stats
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Topic", data.get("topic", "N/A"))
    with col2:
        st.metric("Articles Found", data.get("total_articles", 0))
    with col3:
        st.metric("Successfully Summarized", len(data.get("summaries", [])))

    if data.get("skipped", 0) > 0:
        st.warning(f"⚠️ Skipped {data.get('skipped')} article(s) with invalid content")

    st.divider()

    # Display summaries
    st.subheader("📄 Article Summaries")

    summaries = data.get("summaries", [])
    if summaries:
        for i, summary in enumerate(summaries, 1):
            with st.container(border=True):
                st.markdown(f"### Article {i}: {summary.get('title', 'Unknown')}")

                url = summary.get('url', '#')
                st.markdown(f"🔗 [Read full article]({url})")

                st.markdown("**Summary:**")
                st.write(summary.get('summary', 'No summary available'))
                st.divider()
    else:
        st.info("No summaries available")

    # Report info
    st.divider()
    st.subheader("📋 Report Details")
    report_path = data.get("report_path", "N/A")
    st.code(f"Report saved to: {report_path}", language="text")

    # Clear button
    if st.button("🗑️ Clear Results", use_container_width=True):
        st.session_state.result = None
        st.session_state.error = None
        st.session_state.loading = False
        st.rerun()

# Footer
st.divider()
st.markdown("""
<div style="text-align: center; color: gray; font-size: 12px;">
Made with ❤️ | Smart News Summarizer v1.0
</div>
""", unsafe_allow_html=True)
