import streamlit as st

num1=st.number_input('Enter the input 1:')
num2=st.number_input('Enter the input 2:')
Add= st.button('Add')
Substract= st.button('Substract')
Multiply= st.button('Multiply')
Divide= st.button('Divide')
if Add:
    st.success(f"Sum of {num1} and {num2} is {num1 + num2}")
elif Substract:
    st.success(f"difference of {num1} and {num2} is {num1 - num2}")
elif Multiply:
    st.success(f"product of {num1} and {num2} is {num1 * num2}")
elif Divide: 
    if num2==0:
        st.error('Divide by zero error')
    else:
        st.success(f"Divisor of {num1} and {num2} is {num1 / num2}")