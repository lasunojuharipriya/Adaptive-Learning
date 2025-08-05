import streamlit as st 
import os
import home,performance,settings 

st.set_page_config(page_title="Adaptive Learner")
st.title("Adaptive Learner")
tab_titles=["home","performance","settings"]
tab=st.tabs(tab_titles)

with tab[0]:
    st.title("Home")
    home.run()
with tab[1]:
    st.title("Performance")
    performance.run()
with tab[2]:
    st.title("Settings")
    settings.run()        
