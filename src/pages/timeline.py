import streamlit as st
import pandas as pd
import plotly.express as px
from src.utils import section_header, strategic_briefing

def show():
    section_header("The Long Vigil: Cold War Timeline")
    
    timeline_data = pd.DataFrame({
        "Year": [1949, 1955, 1961, 1962, 1989, 1991],
        "Event": ["NATO Founded", "Warsaw Pact", "Berlin Crisis", "Cuban Missile", "Wall Falls", "USSR Collapse"],
        "Description": [
            "North Atlantic Treaty signed in Washington, D.C.",
            "Soviet-led response to West Germany joining NATO.",
            "Standoff over the status of Berlin.",
            "Closest the world came to nuclear war.",
            "Symbolic end of the division of Europe.",
            "The dissolution of the USSR ends the Cold War."
        ]
    })

    fig = px.scatter(
        timeline_data,
        x="Year",
        y=[1]*len(timeline_data),
        text="Event",
        size=[20]*len(timeline_data),
        template="plotly_dark",
    )

    fig.update_traces(textposition="top center", marker=dict(color='#00e5ff', symbol='diamond'))
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        yaxis_showticklabels=False,
        yaxis_title=None,
        font_color="#9be8ff",
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.write("### Detailed Chronology")
        for _, row in timeline_data.iterrows():
            with st.expander(f"{row['Year']} - {row['Event']}"):
                st.write(row['Description'])
    
    with col2:
        strategic_briefing(
            "Cold War Doctrine",
            "The era was defined by 'Containment' and 'Massive Retaliation'. NATO's primary goal was preventing a conventional Soviet sweep across the Fulda Gap while maintaining nuclear parity.",
            tag="HISTORICAL ANALYSIS"
        )
