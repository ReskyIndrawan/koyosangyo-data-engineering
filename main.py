import streamlit as st

# ----Page Setup----

page1 = st.Page(
    page="views/readme.py", title="Readme", icon=":material/article:", default=True
)

page2 = st.Page(
    page="views/data_structure.py", title="Data Structure", icon=":material/table:"
)

page3 = st.Page(
    page="views/analytics.py", title="Analytics", icon=":material/analytics:"
)

pg = st.navigation(pages=[page1, page2, page3])


# ----Shared on all pages----
# st.logo("./assets/images/logo.png", size="large")
st.sidebar.text("Created by Resky Indrawan")

pg.run()
