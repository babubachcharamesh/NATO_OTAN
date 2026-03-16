import streamlit as st
import pandas as pd
import plotly.express as px
from src.utils import section_header, strategic_briefing

def show():
    section_header("Global Power Balance")
    
    power = pd.DataFrame({
        "Entity": ["NATO", "Russia", "China"],
        "Personnel": [3300000, 1150000, 2000000],
        "Aircraft": [20600, 4100, 3200],
        "Tanks": [12100, 12500, 4900],
        "Submarines": [140, 70, 78],
        "Tactical_Intel": [95, 80, 85],
        "Cyber_Capability": [98, 92, 94]
    })

    col1, col2 = st.columns([1, 2])
    
    with col1:
        metric = st.selectbox("Select Capability Metric", ["Personnel", "Aircraft", "Tanks", "Submarines"])
        st.write("---")
        strategic_briefing(
            "Qualitative Superiority",
            "While raw numbers (especially tanks) may favor Russia, NATO maintains a significant lead in 'Force Multipliers': AWACS, ISR, air superiority, and cyber integration.",
            tag="INTEL REPORT"
        )
        st.write("---")
        st.info("**Technological Edge**: NATO's 5th generation fighter fleet (F-35) outnumbers all other nations combined.")

    with col2:
        fig = px.bar(
            power, 
            x="Entity", 
            y=metric, 
            color="Entity",
            text_auto='.2s',
            template="plotly_dark",
            title=f"Total {metric} Comparison",
            color_discrete_map={"NATO": "#00e5ff", "Russia": "#ff4b4b", "China": "#ffcc00"}
        )

        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font_color="#9be8ff",
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)

    st.write("### Qualitative Capability Index")
    st.markdown("""
    | Domain | NATO Index | Russia Index | China Index |
    | :--- | :---: | :---: | :---: |
    | **Cyber Resilience** | 98 | 92 | 94 |
    | **Satellite Intelligence** | 99 | 85 | 88 |
    | **Naval Power Projection** | 96 | 70 | 82 |
    | **Air Superiority** | 100 | 78 | 80 |
    """)
    st.caption("Quantitative data via Global Firepower / Qualitative Index via StratIntel Internal Analysis.")
