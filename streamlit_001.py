import streamlit as st
st.write("First app")
st.title("First app")
st.header("First app")
st.text('enter a name')
st.text_input('enter text')
a=st.number_input('enter a number')
st.button('Click')
st.selectbox('what you want select',
            ['Add','Subtract', 'Multiply', 'Divide'])
st.checkbox('Add',
            ['Add'])
st.checkbox('Subtract',
            ['Subtract'])
st.checkbox('Multiply',
            ['Multiply'])
st.checkbox('Divide',
            ['Divide'])
st.radio('what you want select',
           ['Add','Subtract', 'Multiply', 'Divide'])


# st.radio()
# st.checkbox()
st.slider("Select your age")