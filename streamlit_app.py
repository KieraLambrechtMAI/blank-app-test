import streamlit as st

st.title("🎈 My new app")
check = st.checkbox('Show text', value=False)

if check == True:
    st.write('Text')
