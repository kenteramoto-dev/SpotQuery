import streamlit as st
import SpotQuery as sq

st.title("SpotQuery")
st.caption("Welcome to SpotQuery: an application for finding places to hang out in Phnom Penh.")
st.markdown("---")

query = st.text_input("🔍 Search a place by name:")

if query:
    results = sq.search(query)
    st.write(f"Found {len(results)} spot(s):")
    st.dataframe(results, use_container_width=True)
else:
    st.dataframe(sq.spots, use_container_width=True)