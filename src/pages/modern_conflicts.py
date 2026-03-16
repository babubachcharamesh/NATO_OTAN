import streamlit as st
from src.utils import section_header, card_markdown

def show():
    section_header("Modern Security Challenges")
    
    challenges = [
        "**Russian Invasion of Ukraine (2022)**: The largest conflict in Europe since WWII, fundamentally shifting NATO's focus back to territorial defense.",
        "**Baltic & Eastern Flank Security**: Increased troop presence (Enhanced Forward Presence) in Poland and the Baltic states.",
        "**Cyber & Hybrid Warfare**: NATO now recognizes cyber space as a domain of operations, similar to land, sea, and air.",
        "**Climate Change**: Addressing the security implications of environmental shifts and resource competition.",
        "**Chinese Military Rise**: NATO's 2022 Strategic Concept identified China's policies as a challenge to NATO's interests and security."
    ]
    
    content = "Modern NATO security concerns include:\n\n" + "\n\n".join([f"• {c}" for c in challenges])
    card_markdown(content)
    
    st.warning("NATO continues to adapt its Strategic Concept to meet these evolving threats.")
