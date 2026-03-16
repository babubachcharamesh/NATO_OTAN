import streamlit as st
from src.utils import section_header

def show():
    section_header("Search NATO Historical Events")
    
    events = [
        "Berlin Blockade 1948 - Soviet Union blocks Western Access to Berlin.",
        "NATO Founded 1949 - North Atlantic Treaty signed.",
        "Korean War 1950 - NATO members contribute forces to UN command.",
        "Greece & Turkey Join 1952 - First enlargement of the alliance.",
        "Warsaw Pact Formation 1955 - Eastern Bloc military alliance.",
        "Suez Crisis 1956 - Strains in the alliance.",
        "France Withdraws from Command 1966 - De Gaulle seeks strategic independence.",
        "Helsinki Accords 1975 - Efforts to reduce Cold War tensions.",
        "Soviet Invasion of Afghanistan 1979 - NATO-Soviet relations freeze.",
        "Berlin Wall Fall 1989 - Symbolic end of the Cold War.",
        "Soviet Union Collapse 1991 - NATO transitions to new roles.",
        "Bosnia Intervention 1995 - First major NATO combat operation.",
        "9/11 Article 5 Invocation 2001 - Only time Article 5 has been invoked.",
        "Ukraine War 2022 - Russia invades Ukraine, NATO reinforces Eastern Flank."
    ]
    
    query = st.text_input("Search Events (e.g., '1949', 'Cold War', 'War')", placeholder="Type here to search...")
    
    if query:
        results = [e for e in events if query.lower() in e.lower()]
        if results:
            st.write(f"Found {len(results)} events:")
            for r in results:
                st.markdown(f"🔹 {r}")
        else:
            st.warning("No events found matching that query.")
    else:
        st.info("Enter a keyword or year to search NATO's historical database.")
