import streamlit as st
st.text_input('enter text')
st.number_input('enter a number')
st.button('Add')
st.success(f"the addition of {10} and {20} is {10+20}")