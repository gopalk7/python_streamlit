import streamlit as st

# Page config
st.set_page_config(page_title="Calculator", page_icon="🧮", layout="centered")

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.calc-title {
    text-align:center;
    font-size:40px;
    font-weight:bold;
    color:#2c3e50;
}
.result-box {
    padding:15px;
    border-radius:10px;
    background:#e8f4ff;
    font-size:20px;
    text-align:center;
    margin-top:20px;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<p class="calc-title">🧮 Streamlit Calculator</p>', unsafe_allow_html=True)
st.write("Simple calculator using Streamlit")

# Input section
col1, col2 = st.columns(2)

with col1:
    num1 = st.number_input("Enter first number")

with col2:
    num2 = st.number_input("Enter second number")

st.write("")

# Button layout
c1, c2, c3, c4 = st.columns(4)

with c1:
    add = st.button("➕ Add")

with c2:
    sub = st.button("➖ Subtract")

with c3:
    mul = st.button("✖ Multiply")

with c4:
    div = st.button("➗ Divide")

result = None
error = None

if add:
    result = num1 + num2

elif sub:
    result = num1 - num2

elif mul:
    result = num1 * num2

elif div:
    if num2 == 0:
        error = "Divide by zero error"
    else:
        result = num1 / num2

# Output
if result is not None:
    st.markdown(f'<div class="result-box">Result: {result}</div>', unsafe_allow_html=True)

if error:
    st.error(error)