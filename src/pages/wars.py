import streamlit as st
import pandas as pd
import plotly.express as px
from src.utils import section_header, strategic_briefing

def show():
    section_header("Military Operations & Interventions")
    
    wars = pd.DataFrame({
        "War": ["Bosnia Intervention", "Kosovo War", "Afghanistan War", "Libya Intervention"],
        "Start": [1995, 1999, 2001, 2011],
        "End": [1995, 1999, 2021, 2011],
        "Doctrine": ["Peace Enforcement", "Humanitarian Protection", "Collective Defense", "No-Fly Zone Enforcement"]
    })

    fig = px.timeline(
        wars,
        x_start=pd.to_datetime(wars['Start'], format='%Y'),
        x_end=pd.to_datetime(wars['End'], format='%Y'),
        y="War",
        color="Doctrine",
        template="plotly_dark",
        color_discrete_sequence=['#00e5ff', '#0091ff', '#ffcc00', '#ff4b4b']
    )

    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font_color="#9be8ff",
        showlegend=True
    )

    st.plotly_chart(fig, use_container_width=True)
    
    st.write("---")
    
    col1, col2 = st.columns([1, 2])
    with col1:
        strategic_briefing(
            "Article 5 Precedent",
            "The 2001 invasion of Afghanistan remains the only time Article 5 has been invoked in NATO history, following the 9/11 attacks on the USA.",
            tag="DOCTRINE ALIGNMENT"
        )
    with col2:
        st.write("### Strategic Outcomes")
        st.markdown("""
- **Balkans**: Established NATO as a peacekeeper and stabilizer outside its original borders.
- **Afghanistan**: Highlighted the challenges of long-term counter-insurgency and nation-building.
- **Libya**: Demonstrated precision air-power capabilities but also the complexities of post-intervention stability.
        """)
