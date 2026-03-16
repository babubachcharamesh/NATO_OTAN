import streamlit as st
import pandas as pd
import json
import os
import textwrap

def load_css(file_path):
    with open(file_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def load_nato_data():
    data_path = os.path.join("data", "nato_members.json")
    with open(data_path, "r") as f:
        return pd.DataFrame(json.load(f))

def load_spending_data():
    data_path = os.path.join("data", "spending.csv")
    return pd.read_csv(data_path)

def card_markdown(content):
    st.markdown(f'<div class="card">{textwrap.dedent(content).strip()}</div>', unsafe_allow_html=True)

def section_header(content):
    st.markdown(f'<div class="section-header">{content}</div>', unsafe_allow_html=True)

def strategic_briefing(title, content, tag="INTEL BRIEF"):
    st.markdown(f"""
    <div class="briefing-card">
        <span class="briefing-tag">{tag}</span>
        <div style="font-weight: bold; font-size: 1.2rem; margin-bottom: 0.5rem; color: #fff;">{title}</div>
        <div style="font-size: 0.95rem; color: #9be8ff; line-height: 1.6;">{content}</div>
    </div>
    """, unsafe_allow_html=True)
