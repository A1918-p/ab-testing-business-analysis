import streamlit as st
import os

st.set_page_config(page_title="Executive Summary", page_icon="📄")

st.title("📄 Executive Summary")
st.markdown("---")

# --- BULLETPROOF PATH LOGIC ---
# 1. Get the folder where THIS specific python file lives (the 'pages' folder)
current_dir = os.path.dirname(os.path.abspath(__file__))

# 2. Go up one level to the main project folder
root_dir = os.path.dirname(current_dir)

# 3. Build the exact path to the reports folder
file_path = os.path.join(root_dir, 'reports', 'executive_summary.md')

try:
    with open(file_path, 'r', encoding='utf-8') as file:
        summary_content = file.read()
        
    st.markdown(summary_content)
    
except FileNotFoundError:
    st.error(f"🚨 Still can't find it! Python is looking exactly here: {file_path}")
    st.warning("Double-check your VS Code file explorer. Is the file exactly named `executive_summary.md` inside the `reports` folder? (Make sure Windows didn't name it `executive_summary.md.txt`)")

st.markdown("---")
st.caption("Prepared by your Data Science Team | Data-Driven Decisions")