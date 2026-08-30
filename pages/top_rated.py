import streamlit as st
import SpotQuery as sq

st.title("⭐ Top Rated Spots")

top_n = st.slider("Select number of top spots to display:", 1, 20, 5)

top_df = sq.high_rating(top_n)

st.dataframe(top_df, use_container_width=True)