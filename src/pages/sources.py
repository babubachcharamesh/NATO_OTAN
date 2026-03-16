import streamlit as st
from src.utils import section_header

def show():
    section_header("Academic and Institutional Sources")
    
    sources = {
        "NATO Official Website": "https://www.nato.int",
        "NATO Declassified (History)": "https://www.nato.int/cps/en/natohq/declassified_139339.htm",
        "Britannica - NATO Overview": "https://www.britannica.com/topic/North-Atlantic-Treaty-Organization",
        "Wikipedia - NATO Structure": "https://en.wikipedia.org/wiki/NATO",
        "NATO Enlargement Info": "https://www.nato.int/cps/en/natohq/topics_52044.htm",
        "Council on Foreign Relations - NATO": "https://www.cfr.org/backgrounder/what-nato",
        "IISS Military Balance": "https://www.iiss.org/publications/the-military-balance"
    }
    
    st.write("The following sources provide in-depth information on NATO's history, operations, and structure.")
    
    for k, v in sources.items():
        st.markdown(f"🔗 **[{k}]({v})**")
        
    st.markdown("""
    ---
    *Internal Intelligence Dashboard - Data as of 2024.*
    """)
