import streamlit as st
import plotly.express as px
import pandas as pd
from src.utils import section_header, load_nato_data

def show():
    section_header("NATO Expansion Timeline")
    
    df = load_nato_data()
    # Group by year to see how many joined each year
    expansion_counts = df.groupby('year').size().reset_index(name='New Members')
    expansion_counts['Cumulative Members'] = expansion_counts['New Members'].cumsum()
    
    fig = px.area(expansion_counts, x="year", y="Cumulative Members", 
                  title="Cumulative Growth of NATO Members",
                  color_discrete_sequence=['#00e5ff'],
                  template="plotly_dark")
    
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font_color="#9be8ff"
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.write("### Detailed Expansion Data")
    st.dataframe(df.sort_values('year'), use_container_width=True)
