import streamlit as st
import plotly.express as px
from src.utils import section_header, load_spending_data, strategic_briefing

def show():
    section_header("Defense Spending Analysis")
    
    df = load_spending_data()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("### Spending in Billion USD (2023)")
        fig1 = px.bar(df.sort_values('Spending_Bn_USD', ascending=False), 
                      x="Country", y="Spending_Bn_USD",
                      template="plotly_dark",
                      color_discrete_sequence=['#00e5ff'])
        fig1.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig1, use_container_width=True)
        
    with col2:
        st.write("### Spending as % of GDP")
        fig2 = px.bar(df.sort_values('Percent_GDP', ascending=False), 
                      x="Country", y="Percent_GDP",
                      template="plotly_dark",
                      color_discrete_sequence=['#0091ff'])
        fig2.add_hline(y=2.0, line_dash="dash", line_color="#ff4b4b", annotation_text="NATO 2% Target")
        fig2.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig2, use_container_width=True)
        
    st.write("---")
    
    c1, c2 = st.columns([2, 1])
    with c1:
        strategic_briefing(
            "Economic Pivot: NATO 2% Guideline",
            "Since the 2014 Wales Summit, alliance members have significantly ramped up spending. Following the 2022 invasion of Ukraine, the 2% target is now seen as a 'floor' rather than a 'ceiling'. Germany's 'Zeitenwende' marks a historic shift in European defense spending dynamics.",
            tag="ECONOMIC INTEL"
        )
    with c2:
        st.info("**R&D Focus**: Over 20% of defense spending is now mandated to be allocated to 'Major Equipment and R&D' for all members.")
        st.metric("Aggregate Spending", "$1.2T+", delta="8% YoY")

    st.write("### Budgetary Participation Matrix")
    st.dataframe(df, use_container_width=True)
