import streamlit as st
import pydeck as pdk
from src.utils import section_header, load_nato_data, strategic_briefing

def show():
    section_header("Interactive Deployment Map")
    
    df = load_nato_data()
    
    # Advanced Scatterplot with refined colors
    layer = pdk.Layer(
        'ScatterplotLayer',
        df,
        get_position='[lon, lat]',
        get_radius=250000,
        get_fill_color=[0, 229, 255, 120],
        get_line_color=[0, 229, 255, 255],
        line_width_min_pixels=1,
        pickable=True,
        auto_highlight=True
    )

    view = pdk.ViewState(
        latitude=45,
        longitude=10,
        zoom=2.2,
        pitch=45,
        bearing=0
    )

    r = pdk.Deck(
        layers=[layer],
        initial_view_state=view,
        map_style='mapbox://styles/mapbox/dark-v10',
        tooltip={
            "html": """
            <div style='background: #020111; color: white; padding: 10px; border: 1px solid #00e5ff; border-radius: 8px;'>
                <b>{country}</b><br/>
                Joined: {year}<br/>
                Importance: <i>{strategic_importance}</i><br/>
                Score: {participation_score} / 100
            </div>
            """,
            "style": {"backgroundColor": "transparent", "color": "white"}
        }
    )

    st.pydeck_chart(r)
    
    col1, col2 = st.columns([1, 2])
    with col1:
        strategic_briefing(
            "Geopolitical Anchors",
            "The map reveals three critical focal points: The Arctic (Canada/Norway), The Baltic (Sweden/Finland/Estonia), and the Mediterranean (Turkey/Greece/Italy).",
            tag="MAP ANALYSIS"
        )
    with col2:
        st.write("### Strategic Member Data")
        st.dataframe(df[['country', 'year', 'strategic_importance', 'participation_score', 'strategic_note']], use_container_width=True)
