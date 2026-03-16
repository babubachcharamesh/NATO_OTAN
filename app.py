import streamlit as st
from src.utils import load_css
import src.pages.overview as overview
import src.pages.map as map_page
import src.pages.expansion as expansion
import src.pages.timeline as timeline
import src.pages.wars as wars
import src.pages.modern_conflicts as modern_conflicts
import src.pages.military_power as military_power
import src.pages.defense_spending as defense_spending
import src.pages.search as search
import src.pages.sources as sources

# 1. Page Configuration
st.set_page_config(
    page_title="NATO Geopolitical Intelligence Dashboard",
    layout="wide",
    page_icon="🌍"
)

# 2. Load Custom Cinematic CSS
load_css("src/styles.css")

# 3. Header Styling
st.markdown('<div class="title">NATO Geopolitical Intelligence Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Complete Historical, Military and Strategic Analysis of NATO (1949–Present)</div>', unsafe_allow_html=True)

# 4. Sidebar Navigation
st.sidebar.image("https://www.nato.int/nato_static_fl2014/assets/pictures/images_mf_thumbnails/2014/01/logo-nato.jpg", width=100)
st.sidebar.title("Command Center")

page_selection = st.sidebar.radio(
    "Navigation",
    [
        "Strategic Overview",
        "Interactive Deployment Map",
        "NATO Expansion History",
        "Cold War Timeline",
        "Military Operations",
        "Modern Security Threats",
        "Global Power Balance",
        "Defense Spending Analysis",
        "Intelligence Search",
        "Resources & Sources"
    ]
)

# 5. Routing Logic
pages = {
    "Strategic Overview": overview,
    "Interactive Deployment Map": map_page,
    "NATO Expansion History": expansion,
    "Cold War Timeline": timeline,
    "Military Operations": wars,
    "Modern Security Threats": modern_conflicts,
    "Global Power Balance": military_power,
    "Defense Spending Analysis": defense_spending,
    "Intelligence Search": search,
    "Resources & Sources": sources
}

# 6. Render selected page
pages[page_selection].show()

# 7. Sidebar Footer
st.sidebar.markdown("---")
st.sidebar.caption("NATO Intelligence Dashboard v2.0")