import streamlit as st
import SpotQuery as sq

st.title("🎛️ Filter Spots")
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    cat = st.selectbox("Category", ["All"] + list(sq.spots["Category"].dropna().astype(str).unique()))
    dist = st.selectbox("District", ["All"] + list(sq.spots["District"].dropna().astype(str).unique()))

with col2:
    price = st.selectbox("Price Range", ["All"] + list(sq.spots["PriceRange"].dropna().astype(str).unique()))
    stat = st.selectbox("Status", ["All"] + list(sq.spots["Status"].dropna().astype(str).unique()))

filtered_df = sq.filter_spots(
    category=cat if cat != "All" else None,
    district=dist if dist != "All" else None,
    price_range=price if price != "All" else None,
    status=stat if stat != "All" else None
)

st.write(f"Showing {len(filtered_df)} result(s):")

if filtered_df.empty:
    st.warning("No spots match your filter combination.")
else:
    st.dataframe(filtered_df, use_container_width=True)