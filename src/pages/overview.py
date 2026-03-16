import streamlit as st
from src.utils import card_markdown, section_header, strategic_briefing

def show():
    section_header("Strategic Overview")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        content = """NATO (North Atlantic Treaty Organization) stands as the world's preeminent 
multilateral military alliance. Founded on the principle of **Collective Defense**, 
it serves as a security umbrella for over **one billion people**.

Historically established to counter Soviet expansionism, it has evolved into 
a multifaceted political and military instrument addressing 21st-century threats 
ranging from cyber warfare to global terrorism."""
        card_markdown(content)
        
        st.markdown("### Strategic Posture: SWOT Analysis")
        s1, s2 = st.columns(2)
        with s1:
            st.success("**Strengths**\n- Unmatched military interoperability\n- Unified command structure\n- Nuclear deterrence (US, UK, FR)")
            st.info("**Opportunities**\n- Arctic security consolidation\n- Indo-Pacific partnerships\n- AI-driven cyber defense")
        with s2:
            st.error("**Weaknesses**\n- Dependency on US capabilities\n- Bureaucratic decision speeds\n- Internal political friction")
            st.warning("**Threats**\n- Russian revanchism\n- Hybrid/Grey-zone warfare\n- Chinese military expansion")

    with col2:
        strategic_briefing(
            "Current Threat Level",
            "High readiness posture on the Eastern Flank. Finland & Sweden integration significantly enhances Baltic security control.",
            tag="ALERT: STRATCOM"
        )
        
        st.write("---")
        st.metric("Unified Personnel", "3.3M", help="Active military across all 32 members")
        st.metric("Defense Combined GDP", "$40T+", help="Combined economic power of the alliance")
        st.metric("Nuclear Deterrance", "3 States", help="USA, UK, France")

    st.write("### Tactical Headquarters Map")
    col1, col2, col3 = st.columns(3)
    col1.metric("HQ", "Brussels, BE")
    col2.metric("SHAPE", "Mons, BE")
    col3.metric("Joint Force Cmds", "3 Locations")
