import streamlit as st

st.markdown("""
    <style>
        /* Force sidebar to stack items tightly from the top */
        [data-testid="stSidebarContent"] {
            display: flex !important;
            flex-direction: column !important;
            justify-content: flex-start !important;
            padding-top: 1rem !important;
        }

        /* Order title/header content first */
        [data-testid="stSidebarUserContent"] {
            order: 1 !important;
            padding-bottom: 0rem !important;
        }

        /* Order navigation second and remove top margin gap */
        [data-testid="stSidebarNav"] {
            order: 2 !important;
            margin-top: 0rem !important;
            padding-top: 0rem !important;
        }
        
        /* Reduce horizontal divider margins */
        hr {
            margin-top: 0.5rem !important;
            margin-bottom: 0.5rem !important;
        }
    </style>
""", unsafe_allow_html=True)

home_page = st.Page("pages/home.py", title="Home", icon="🏠", default=True)
filter_page = st.Page("pages/filter.py", title="Filter", icon="🎛️")
top_rated_page = st.Page("pages/top_rated.py", title="Top Rated", icon="⭐")

with st.sidebar:
    st.title("📍 SpotQuery")
    st.caption("Phnom Penh Spot Finder")
    st.markdown("---")

pg = st.navigation({"Main Menu": [home_page, filter_page, top_rated_page]})
pg.run()